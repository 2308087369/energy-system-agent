import os
import sys

# 将项目根目录添加到 python 路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import agent

def test_microgrid():
    print("=== Testing Microgrid Dispatch Agent ===")
    
    # 定义模拟数据
    # 3小时的负荷数据（归一化）
    load_profile = [0.3, 0.8, 0.2]
    
    query = f"""
    Please model and solve a simple microgrid dispatch problem:
    1. Initialize the energy system for 3 time steps.
    2. Create an electricity bus named 'bus_microgrid'.
    3. Add a diesel generator (Source) named 'diesel' connected to 'bus_microgrid' with variable costs of 0.5 and nominal capacity of 100 kW.
    4. Add a grid connection (Source) named 'grid' connected to 'bus_microgrid' with variable costs of 0.2 (cheaper than diesel).
    5. Add a load (Sink) named 'load' connected to 'bus_microgrid' with a nominal value of 80 kW and the following 3-hour normalized load profile: {load_profile}.
    6. Solve the model using 'cbc' solver.
    7. Visualize the results with title 'Microgrid Dispatch Results' and save it as 'microgrid_dispatch.png'.
    """
    
    try:
        print("Invoking Agent for Microgrid modeling...")
        result = agent.invoke({
            "messages": [{"role": "user", "content": query}]
        })
        
        response = result["messages"][-1].content
        print("\nAgent Response:")
        print(response)
        print("\nMicrogrid Test Completed Successfully.")
        
    except Exception as e:
        print(f"Error during Microgrid test: {str(e)}")

if __name__ == "__main__":
    test_microgrid()
