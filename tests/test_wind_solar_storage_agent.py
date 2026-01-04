import os
import sys

# 将项目根目录添加到 python 路径
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import agent

def test_wind_solar_storage():
    print("=== Testing Wind-Solar-Storage System Agent ===")
    
    # 定义模拟数据 (24小时)
    pv_profile = [0, 0, 0, 0, 0, 0.1, 0.3, 0.6, 0.8, 0.9, 1.0, 0.9, 0.8, 0.6, 0.3, 0.1, 0, 0, 0, 0, 0, 0, 0, 0]
    wind_profile = [0.5, 0.6, 0.7, 0.8, 0.8, 0.7, 0.5, 0.4, 0.3, 0.2, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 0.9, 0.8, 0.7, 0.6, 0.5]
    load_profile = [0.4, 0.3, 0.3, 0.3, 0.4, 0.6, 0.8, 0.9, 0.8, 0.7, 0.7, 0.7, 0.8, 0.8, 0.9, 1.0, 1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.5, 0.4]
    
    query = f"""
    Please model and optimize a Wind-Solar-Storage integrated system:
    1. Initialize for 24 hours.
    2. Create an electricity bus 'bus_hybrid'.
    3. Add a Solar PV (Source) named 'pv' with 150 kW capacity and this profile: {pv_profile}.
    4. Add a Wind Turbine (Source) named 'wind' with 100 kW capacity and this profile: {wind_profile}.
    5. Add a Battery Storage (Storage) named 'battery' with 200 kWh capacity, 0.9 efficiency for both in/out, and 0.01 loss rate.
    6. Add a load (Sink) named 'demand' with 120 kW nominal value and this profile: {load_profile}.
    7. Solve the model.
    8. Visualize the dispatch with title 'Wind-Solar-Storage Optimization' and save it as 'hybrid_system.png'.
    """
    
    try:
        print("Invoking Agent for Hybrid System modeling...")
        result = agent.invoke({
            "messages": [{"role": "user", "content": query}]
        })
        
        response = result["messages"][-1].content
        print("\nAgent Response:")
        print(response)
        print("\nWind-Solar-Storage Test Completed Successfully.")
        
    except Exception as e:
        print(f"Error during Hybrid System test: {str(e)}")

if __name__ == "__main__":
    test_wind_solar_storage()
