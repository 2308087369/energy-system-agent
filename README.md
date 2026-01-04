# Energy-system-agent

中文版 | [English Version](./README_EN.md)

**Energy-system-agent** 是一个基于 LangChain Agent 构建的智能能源系统建模助手。它将强大的 `oemof.solph` 能源系统建模库封装为 Agent 工具，使用户能够通过自然语言交互，快速构建、测试和求解复杂的能源系统优化模型。

---

## **核心特性**

- **自然语言建模**：无需编写复杂的 Python 代码，通过对话即可定义总线（Bus）、源（Source）、汇（Sink）、转换器（Converter）和存储（Storage）。
- **智能工具集成**：基于 LangChain Agent，自动调用 `oemof` 工具链进行系统初始化、组件添加、模型求解及结果可视化。
- **持久化建模环境**：内置持久化的 IPython 环境，支持在对话过程中复用变量、逐步调整模型参数。
- **多接口支持**：
    - **终端交互**：提供交互式命令行界面。
    - **后端 API**：支持流式输出的 FastAPI 后端，便于集成到 Web 应用。

---

## **快速开始**

### **1. 环境配置**

确保已安装 Python 3.10+，并安装相关依赖：

```bash
pip install -r requirements.txt
```

在根目录下创建 `.env` 文件，并配置必要的环境变量（可参考 `.env_example`）：

```env
MODEL_NAME=your-model-name
OPENAI_BASE_URL=your-base-url
OPENAI_API_KEY=your-api-key
TEMPERATURE=0
```

### **2. 运行项目**

#### **交互式终端对话**
运行主入口脚本，启动终端对话机器人：
```bash
python main.py
```

#### **流式后端 API**
启动 FastAPI 后端服务（示例）：
```bash
python backend_main.py
```

### **3. 演示与测试**
`tests/` 目录下包含了多个示例脚本，展示了如何通过 Agent 构建不同类型的能源系统：
- `test_microgrid_agent.py`: 微电网系统建模演示。
- `test_wind_solar_storage_agent.py`: 风光储系统建模演示。

---

## **oemof.solph 建模基础**

oemof.solph 是本项目核心的建模引擎，它基于图论方法，将能源系统抽象为：

- **节点 (Nodes)**：
    - **Bus（总线）**：能量枢纽，遵循能量守恒。
    - **Source（源）**：能量输入（如 PV、风电）。
    - **Sink（汇）**：能量需求（如电力负荷）。
    - **Converter（转换器）**：能量转换（如电锅炉、热泵）。
    - **Storage（存储）**：能量吞吐（如电池、蓄热槽）。
- **流 (Flows)**：连接各节点的能量路径。

---

## **环境与求解器安装指南**

为了正常运行优化模型，必须安装至少一个数学求解器。

### **1. 安装开源求解器**

在 Linux (Ubuntu/Debian) 上，建议安装 `cbc` 或 `glpk`：

```bash
# 安装 CBC 求解器 (推荐)
sudo apt-get update
sudo apt-get install coinor-cbc

# 安装 GLPK 求解器
sudo apt-get install glpk-utils
```

### **2. 验证安装**

你可以运行以下命令来检查 `oemof` 环境及求解器的安装状态：

```bash
oemof_installation_test
```

### **3. 当前求解器状态**

| 求解器 (Solver) | 状态 (Status) | 说明 |
| :--- | :--- | :--- |
| **cbc** | ✅ 已安装 | 推荐使用的开源混合整数线性规划求解器 |
| **glpk** | ✅ 已安装 | 开源线性规划求解器 |
| **gurobi/cplex** | ❌ 未安装 | 商业求解器（如需使用请自行获取许可） |

---

## **目录结构**

- [main.py](./main.py): 交互式终端对话主脚本。
- [backend_main.py](./backend_main.py): 流式输出后端示例脚本。
- [tools/](./tools/): 封装好的 `oemof` 工具集，供 Agent 调用。
- [tests/](./tests/): 演示与功能测试脚本。
- [docs/](./docs/): 包含 `oemof` 官方教程与参考文档。
- [oemof-solph/](./oemof-solph/): `oemof-solph` 核心库源码参考。

---
*最后更新日期: 2026-01-04*
