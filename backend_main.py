import json
import asyncio
from typing import AsyncGenerator
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.tools import tool
from tools.tools import get_oemof_tools
from langchain_openai import ChatOpenAI
from typing_extensions import TypedDict
import logging
import dotenv
import os

dotenv.load_dotenv()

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

# 初始化 OpenAI 兼容的 LLM（阿里云 DashScope）
llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME"),
    base_url=os.getenv("OPENAI_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=float(os.getenv("TEMPERATURE")),
)

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ==================== 定义工具 ====================
# 获取 oemof 工具
tools = get_oemof_tools()

# ==================== 创建 Agent ====================
# 创建生产级 agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
)

# ==================== FastAPI 应用 ====================
app = FastAPI(title="Agent Streaming API")

# 添加 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    query: str


async def generate_stream(query: str) -> AsyncGenerator[str, None]:
    """
    逐 token 流式输出 Agent 响应
    
    这个函数使用 stream_mode="messages" 来获取 LLM token 级别的流
    """
    try:
        # 执行 agent 流
        current_text = ""
        tool_calls_info = []
        
        for message_chunk, metadata in agent.stream(
            {"messages": [{"role": "user", "content": query}]},
            stream_mode="messages"  # 关键：token 级流式
        ):
            # 获取节点信息
            node_name = metadata.get("langgraph_node", "")
            
            # 处理来自 model 节点的 token
            if node_name == "model" and message_chunk.content:
                current_text += message_chunk.content
                
                # 实时发送 token
                event = {
                    "type": "token",
                    "data": message_chunk.content,
                    "node": node_name
                }
                yield json.dumps(event, ensure_ascii=False) + "\n"
                logger.info(f"Token: {message_chunk.content}")
            
            # 捕获工具调用信息
            elif node_name == "model" and hasattr(message_chunk, 'tool_calls'):
                if message_chunk.tool_calls:
                    for tool_call in message_chunk.tool_calls:
                        tool_calls_info.append({
                            "name": tool_call.get("name"),
                            "args": tool_call.get("args")
                        })
                        event = {
                            "type": "tool_call",
                            "data": {
                                "tool": tool_call.get("name"),
                                "args": tool_call.get("args")
                            },
                            "node": node_name
                        }
                        yield json.dumps(event, ensure_ascii=False) + "\n"
                        logger.info(f"Tool call: {tool_call.get('name')}")
        
        # 发送完成信号，包含完整回复
        event = {
            "type": "done",
            "data": current_text,
            "tool_calls": tool_calls_info
        }
        yield json.dumps(event, ensure_ascii=False) + "\n"
        logger.info("Stream completed")
        
    except Exception as e:
        logger.error(f"流式处理错误: {str(e)}")
        error_event = {
            "type": "error",
            "error": str(e)
        }
        yield json.dumps(error_event, ensure_ascii=False) + "\n"


@app.post("/chat/stream")
async def chat_stream(request: QueryRequest):
    """
    流式聊天端点
    返回 SSE（Server-Sent Events）格式
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="查询不能为空")
    
    logger.info(f"收到查询: {request.query}")
    
    return StreamingResponse(
        generate_stream(request.query),
        media_type="application/x-ndjson",  # 每行一个 JSON
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


@app.post("/chat/sync")
async def chat_sync(request: QueryRequest):
    """
    非流式聊天端点（用于对比）
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="查询不能为空")
    
    result = agent.invoke(
        {"messages": [{"role": "user", "content": request.query}]}
    )
    
    # 获取最后的 AI 消息
    last_message = result["messages"][-1]
    
    return {
        "query": request.query,
        "response": getattr(last_message, "content", str(last_message)),
        "status": "completed"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )