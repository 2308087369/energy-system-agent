import json
from langchain.tools import tool
from typing import Optional, List, Dict, Any
from .ipython_manager import manager
import logging

logger = logging.getLogger(__name__)

# 全局变量，记录当前活跃的会话 ID
_active_session_id = None
_code_history = []

def _get_session():
    if _active_session_id is None:
        return None
    return manager.get_session(_active_session_id)

def _format_tool_result(success: bool, message: str, data: Any = None) -> str:
    """统一工具返回格式为 JSON 字符串"""
    return json.dumps({
        "success": success,
        "message": message,
        "data": data
    }, ensure_ascii=False)

@tool
def start_modeling_session(force_new: bool = False) -> str:
    """
    确保交互式建模会话已启动并准备好环境。
    
    输入参数:
    - force_new (bool): 是否强制终止当前会话并开启新会话。默认为 False，即尽可能复用现有会话。

    返回结果:
    - success (bool): 会话是否成功启动或已就绪。
    - message (str): 状态描述信息，包括 Session ID。
    - data (dict): 包含 session_id 的字典。
    """
    global _active_session_id, _code_history
    
    if not force_new and _active_session_id:
        session = manager.get_session(_active_session_id)
        if session and session.is_active:
            return _format_tool_result(True, f"正在使用现有活跃会话。Session ID: {_active_session_id}", {"session_id": _active_session_id})

    if _active_session_id:
        manager.stop_session(_active_session_id)

    _active_session_id = manager.create_session()
    
    _code_history = [
        "import pandas as pd",
        "import os",
        "from oemof.solph import EnergySystem, Bus, Flow, Model, views",
        "from oemof.solph.components import Source, Sink, Converter, GenericStorage",
        "import matplotlib.pyplot as plt",
        "class SessionState:",
        "    def __init__(self):",
        "        self.es = None",
        "        self.buses = {}",
        "        self.results = None",
        "session = SessionState()"
    ]
    return _format_tool_result(True, f"会话已启动。Session ID: {_active_session_id}。环境已就绪，请先调用 init_energy_system。", {"session_id": _active_session_id})

@tool
def run_custom_code(code: str) -> str:
    """
    在当前的持久化 IPython 会话中运行自定义 Python 代码。支持多行代码。
    
    输入参数:
    - code (str): 要执行的 Python 源代码字符串。

    返回结果:
    - success (bool): 代码是否成功执行。
    - message (str): 执行后的标准输出或错误信息。
    - data (dict): 包含代码执行的原始 result。
    """
    session = _get_session()
    if not session:
        return _format_tool_result(False, "没有活跃的会话，请先调用 start_modeling_session。")
    
    result = session.run_code(code)
    if result["status"] == "success":
        _code_history.append(code)
        output = result["output"]
        res = result["result"]
        return _format_tool_result(True, output if output else "执行成功（无输出）", {"result": res})
    else:
        return _format_tool_result(False, f"代码运行失败: {result['error']}", {"output": result['output']})

@tool
def init_energy_system(time_steps: int = 24) -> str:
    """
    初始化能源系统对象（EnergySystem）。这是建模全流程的第一步，必须执行。
    
    输入参数:
    - time_steps (int): 模拟的时间步总数，默认为 24（小时）。

    返回结果:
    - success (bool): 初始化是否成功。
    - message (str): 初始化状态描述。
    - data (dict): 包含初始化的时间步数。
    """
    code = f"""
date_time_index = pd.date_range('2024-01-01', periods={time_steps}, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {{}}
print(f"EnergySystem initialized with {time_steps} time steps.")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    return _format_tool_result(res_json["success"], res_json["message"], {"time_steps": time_steps})

@tool
def add_bus(label: str) -> str:
    """
    在能源系统中创建并添加一个总线（Bus）节点。总线是连接源、汇和转换器的枢纽。
    
    输入参数:
    - label (str): 总线的唯一名称（如 'bus_elec', 'bus_heat'）。

    返回结果:
    - success (bool): 添加是否成功。
    - message (str): 详细信息或错误描述。
    - data (dict): 包含 label。
    """
    code = f"""
if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if '{label}' in session.buses:
    print("Bus '{label}' already exists.")
else:
    bus = Bus(label='{label}')
    session.buses['{label}'] = bus
    session.es.add(bus)
    print("Bus '{label}' added successfully.")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    return _format_tool_result(res_json["success"], res_json["message"], {"label": label})

@tool
def add_source(label: str, bus_label: str, variable_costs: float = 0, nominal_value: Optional[float] = None, fix: Optional[List[float]] = None) -> str:
    """
    添加一个能源输入源（Source），并将其连接到指定的总线。
    
    输入参数:
    - label (str): 能源源的名称。
    - bus_label (str): 要连接的目标总线名称。
    - variable_costs (float): 每单位能源的边际成本（默认为 0）。
    - nominal_value (float, optional): 额定功率（最大容量）。如果提供了 fix 参数，则 nominal_value 作为缩放因子。
    - fix (List[float], optional): 归一化的时间序列数据（如太阳能出力序列）。

    返回结果:
    - success (bool): 添加是否成功。
    - message (str): 详细信息。
    - data (dict): 包含 label 和关联的 bus_label。
    """
    nom_val_str = f"nominal_value={nominal_value}" if nominal_value is not None else ""
    fix_str = f"fix={fix}" if fix is not None else ""
    params = [p for p in [f"variable_costs={variable_costs}", nom_val_str, fix_str] if p]
    params_str = ", ".join(params)
    code = f"""
if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if '{bus_label}' not in session.buses:
    raise ValueError(f"Bus '{{bus_label}}' not found. Please add the bus first.")
source = Source(
    label='{label}',
    outputs={{session.buses['{bus_label}']: Flow({params_str})}}
)
session.es.add(source)
print("Source '{label}' added and connected to '{bus_label}'.")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    return _format_tool_result(res_json["success"], res_json["message"], {"label": label, "bus": bus_label})

@tool
def add_sink(label: str, bus_label: str, nominal_value: Optional[float] = None, fix: Optional[List[float]] = None) -> str:
    """
    添加一个能源需求汇（Sink），并将其连接到指定的总线。
    
    输入参数:
    - label (str): 负荷汇的名称。
    - bus_label (str): 要连接的目标总线名称。
    - nominal_value (float, optional): 负荷的额定值或需求量。如果提供了 fix 参数，则 nominal_value 作为缩放因子。
    - fix (List[float], optional): 归一化的时间序列数据（如电力负荷序列）。

    返回结果:
    - success (bool): 添加是否成功。
    - message (str): 详细信息。
    - data (dict): 包含 label 和关联的 bus_label。
    """
    nom_val_str = f"nominal_value={nominal_value}" if nominal_value is not None else ""
    fix_str = f"fix={fix}" if fix is not None else ""
    params = [p for p in [nom_val_str, fix_str] if p]
    params_str = ", ".join(params)
    code = f"""
if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if '{bus_label}' not in session.buses:
    raise ValueError(f"Bus '{{bus_label}}' not found. Please add the bus first.")
sink = Sink(
    label='{label}',
    inputs={{session.buses['{bus_label}']: Flow({params_str})}}
)
session.es.add(sink)
print("Sink '{label}' added and connected to '{bus_label}'.")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    return _format_tool_result(res_json["success"], res_json["message"], {"label": label, "bus": bus_label})

@tool
def add_storage(label: str, bus_label: str, nominal_capacity: float, loss_rate: float = 0, efficiency_in: float = 1, efficiency_out: float = 1, initial_storage_level: float = 0.5) -> str:
    """
    添加一个通用储能组件（GenericStorage），如电池或蓄热罐。
    
    输入参数:
    - label (str): 储能组件的名称。
    - bus_label (str): 关联的总线名称。
    - nominal_capacity (float): 储能系统的额定容量。
    - loss_rate (float): 储能的自放电率（每时间步的损失比例，默认为 0）。
    - efficiency_in (float): 充电效率（默认为 1）。
    - efficiency_out (float): 放电效率（默认为 1）。
    - initial_storage_level (float): 初始储能水平（比例，0-1 之间，默认为 0.5）。

    返回结果:
    - success (bool): 添加是否成功。
    - message (str): 详细信息。
    - data (dict): 包含 label 和关联的 bus_label。
    """
    code = f"""
if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if '{bus_label}' not in session.buses:
    raise ValueError(f"Bus '{{bus_label}}' not found. Please add the bus first.")
storage = GenericStorage(
    label='{label}',
    inputs={{session.buses['{bus_label}']: Flow()}},
    outputs={{session.buses['{bus_label}']: Flow()}},
    nominal_capacity={nominal_capacity},
    loss_rate={loss_rate},
    initial_storage_level={initial_storage_level},
    inflow_conversion_factor={efficiency_in},
    outflow_conversion_factor={efficiency_out}
)
session.es.add(storage)
print("Storage '{label}' added and connected to '{bus_label}'.")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    return _format_tool_result(res_json["success"], res_json["message"], {"label": label, "bus": bus_label})

@tool
def add_converter(label: str, input_bus: str, output_bus: str, efficiency: float) -> str:
    """
    添加一个能量转换器（Converter），连接输入总线和输出总线（如锅炉、热泵）。
    
    输入参数:
    - label (str): 转换器的名称。
    - input_bus (str): 输入端的总线名称。
    - output_bus (str): 输出端的总线名称。
    - efficiency (float): 转换效率（如 0.9 代表 90%）。

    返回结果:
    - success (bool): 添加是否成功。
    - message (str): 详细信息。
    - data (dict): 包含 label, input_bus 和 output_bus。
    """
    code = f"""
if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if '{input_bus}' not in session.buses or '{output_bus}' not in session.buses:
    raise ValueError(f"One or both buses ({{input_bus}}, {{output_bus}}) not found.")
converter = Converter(
    label='{label}',
    inputs={{session.buses['{input_bus}']: Flow()}},
    outputs={{session.buses['{output_bus}']: Flow()}},
    conversion_factors={{session.buses['{output_bus}']: {efficiency}}}
)
session.es.add(converter)
print("Converter '{label}' added ({{input_bus}} -> {{output_bus}}).")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    return _format_tool_result(res_json["success"], res_json["message"], {"label": label, "from": input_bus, "to": output_bus})

@tool
def solve_model(solver: str = 'cbc') -> str:
    """
    根据已添加的组件构建数学优化模型并调用求解器求解。
    
    输入参数:
    - solver (str): 使用的求解器名称，默认为 'cbc'。

    返回结果:
    - success (bool): 优化是否成功找到解。
    - message (str): 优化结果摘要，包括目标函数值和结果保存路径。
    - data (dict): 包含 objective_value 和 results_csv_path。
    """
    session = _get_session()
    if not session:
        return _format_tool_result(False, "没有活跃的会话。")

    code = f"""
if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")

if not session.es.nodes:
    raise ValueError("The EnergySystem is empty. Please add some components before solving.")

model = Model(session.es)
solve_res = model.solve(solver_name='{solver}')

from pyomo.opt import TerminationCondition
is_optimal = solve_res.solver.termination_condition == TerminationCondition.optimal

try:
    results = model.results()
    session.results = results
    results_path = os.path.join(RESULTS_DIR, "results.csv")
    all_sequences = []
    for key, data in results.items():
        if 'sequences' in data:
            df = data['sequences']
            df.columns = [f"{{key}}->{{col}}" for col in df.columns]
            all_sequences.append(df)

    if all_sequences:
        results_df = pd.concat(all_sequences, axis=1)
        results_df.to_csv(results_path)
        msg = f"Optimization finished. Objective value: {{model.objective()}}. Results saved to {{results_path}}"
        print(msg)
    else:
        print("Optimization finished, but no sequence results found.")
except Exception as e:
    print(f"Error during result processing: {{str(e)}}")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    
    if res_json["success"]:
        script_path = session.save_model_script(_code_history)
        return _format_tool_result(True, f"{res_json['message']}\n完整模型脚本已保存至: {script_path}", {"script_path": script_path})
    else:
        return res_str

@tool
def save_modeling_plot(filename: str) -> str:
    """
    将当前 IPython 会话中活动的 matplotlib 图表（Figure）保存到会话的结果目录。
    
    在调用此工具前，你应当先使用 `run_custom_code` 编写绘图代码（如 plt.plot, plt.stackplot 等）。
    
    输入参数:
    - filename (str): 保存的文件名（如 'dispatch_chart.png'）。

    返回结果:
    - success (bool): 保存是否成功。
    - message (str): 包含文件完整保存路径的信息。
    - data (dict): 包含 figure_path。
    """
    session = _get_session()
    if not session:
        return _format_tool_result(False, "没有活跃的会话。")

    code = f"""
import os
results_path = os.path.join(RESULTS_DIR, "{filename}")
plt.savefig(results_path)
plt.close()
print(f"Plot saved to {{results_path}}")
"""
    res_str = run_custom_code.invoke(code)
    res_json = json.loads(res_str)
    
    if res_json["success"]:
        import re
        match = re.search(r"Plot saved to (.*)", res_json["message"])
        path = match.group(1) if match else ""
        return _format_tool_result(True, res_json["message"], {"figure_path": path})
    else:
        return res_str

@tool
def stop_modeling_session() -> str:
    """
    结束当前建模会话，终止后台 IPython 进程并释放相关资源。
    
    输入参数:
    - 无

    返回结果:
    - success (bool): 会话是否成功结束。
    - message (str): 状态说明。
    - data (dict): 包含已结束的 session_id。
    """
    global _active_session_id
    if _active_session_id:
        manager.stop_session(_active_session_id)
        old_id = _active_session_id
        _active_session_id = None
        return _format_tool_result(True, f"会话 {old_id} 已成功结束并释放资源。", {"session_id": old_id})
    return _format_tool_result(False, "没有活跃的会话可以结束。")


def get_oemof_tools():
    return [
        start_modeling_session, 
        run_custom_code, 
        init_energy_system, 
        add_bus, 
        add_source, 
        add_sink, 
        add_storage,
        add_converter, 
        solve_model, 
        save_modeling_plot,
        stop_modeling_session
    ]
