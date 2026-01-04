from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools.tools import get_oemof_tools
import dotenv
import os

dotenv.load_dotenv()

# 初始化 OpenAI 兼容的 LLM（阿里云 DashScope）
llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME"),
    base_url=os.getenv("OPENAI_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=float(os.getenv("TEMPERATURE")),
)

# 获取 oemof 工具
tools = get_oemof_tools()

# 定义系统提示词
system_prompt = """你是一个专业的能源系统建模专家，擅长使用 oemof.solph 库进行能源系统优化建模。
你现在拥有一个持久化的交互式 IPython 建模环境，建模过程中的所有变量和状态都会被保留。

重要建模规则与最佳实践：
1. **会话管理**：开始前调用 `start_modeling_session`。同一任务内请复用会话。
2. **初始化**：必须【首先】调用 `init_energy_system`（仅一次）。默认模拟 24 个小时步。
3. **组件唯一性**：系统中所有组件（Bus, Source, Sink, Converter, Storage）的 `label` 必须全局唯一。
4. **连接逻辑**：
   - 所有的 Source, Sink, Converter, Storage 都必须连接到至少一个 Bus。
   - `add_source` 将能源从外部引入 Bus。
   - `add_sink` 将能源从 Bus 导出到负荷。
   - `add_converter` 实现 Bus 之间的能量转换（如电转热）。
   - `add_storage` 实现 Bus 的能量吞吐，用于平衡波动。
5. **时间序列处理**：
   - 如果用户提供了具体的时间序列数据（如每小时的太阳能出力或负荷），请将其作为 `fix` 参数（List[float]）传入 `add_source` 或 `add_sink`。
   - `fix` 应当是归一化的序列（0到1之间），此时 `nominal_value` 表示最大额定功率，系统会自动计算 `actual_flow = fix * nominal_value`。
6. **求解与可视化**：
   - 构建完成后调用 `solve_model`。它会自动保存模型脚本并输出结果摘要。
   - 求解成功后，你可以利用 `run_custom_code` 编写灵活的可视化脚本，然后调用 `save_modeling_plot` 保存。
   - **可视化示例**：
     - *折线图（各组件出力）*：`plt.figure(); for k,v in session.results.items(): if 'sequences' in v: plt.plot(v['sequences'], label=k); plt.legend(); plt.title('Dispatch')`
     - *堆叠面积图（供需平衡）*：`plt.stackplot(timeindex, [source1_data, source2_data], labels=['Source1', 'Source2'])`
     - *柱状图（总能量统计）*：`plt.bar(['Source', 'Sink'], [total_source, total_sink])`
   - **必须**在绘图代码执行后调用 `save_modeling_plot(filename='xxx.png')`。

建模流程示例：
1. `start_modeling_session`
2. `init_energy_system(time_steps=24)`
3. `add_bus(label='bus_elec')`
4. `add_source(label='pv', bus_label='bus_elec', nominal_value=100, fix=[0.1, 0.2, ...])`
5. `add_sink(label='demand', bus_label='bus_elec', nominal_value=50)`
6. `solve_model(solver='cbc')`
7. 任务结束后 `stop_modeling_session`。

注意：
- 如果报错提示 "EnergySystem not initialized"，说明你需要先执行初始化。
- 对于复杂的逻辑，你可以直接使用 `run_custom_code` 运行原生 Python 代码。
"""

# 创建 Agent (使用环境提供的 create_agent)
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
)

# 运行 agent
if __name__ == "__main__":
    print("=== 能源系统建模助手已启动 ===")
    print("你可以说：'帮我建立一个简单的系统，包含一个电网源、一个电力总线和一个 100kW 的负荷，并求解它。'")
    print("输入 'quit' 或 'exit' 退出对话")
    
    # 初始化对话历史
    conversation_history = []
    
    while True:
        user_input = input("\n你: ")
        
        if user_input.lower() in ['quit', 'exit', '退出']:
            print("助手: 再见！")
            break
        
        # 添加用户消息到历史
        conversation_history.append({
            "role": "user",
            "content": user_input
        })
        
        try:
            # 执行 Agent
            result = agent.invoke({
                "messages": conversation_history
            })
            
            # 获取助手回复并打印
            assistant_response = result["messages"][-1].content
            print(f"助手: {assistant_response}")
            
            # 添加助手回复到历史
            conversation_history.append({
                "role": "assistant",
                "content": assistant_response
            })
            
        except Exception as e:
            print(f"发生错误: {str(e)}")

