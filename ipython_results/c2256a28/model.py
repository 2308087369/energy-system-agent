import pandas as pd
import os
from oemof.solph import EnergySystem, Bus, Flow, Model, views
from oemof.solph.components import Source, Sink, Converter, GenericStorage
import matplotlib.pyplot as plt
class SessionState:
    def __init__(self):
        self.es = None
        self.buses = {}
        self.results = None
session = SessionState()

date_time_index = pd.date_range('2024-01-01', periods=24, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 24 time steps.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'electricity' in session.buses:
    print("Bus 'electricity' already exists.")
else:
    bus = Bus(label='electricity')
    session.buses['electricity'] = bus
    session.es.add(bus)
    print("Bus 'electricity' added successfully.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'electricity' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='grid',
    outputs={session.buses['electricity']: Flow(variable_costs=0.05, nominal_value=1000000.0)}
)
session.es.add(source)
print("Source 'grid' added and connected to 'electricity'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'electricity' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
sink = Sink(
    label='demand',
    inputs={session.buses['electricity']: Flow(nominal_value=100000.0)}
)
session.es.add(sink)
print("Sink 'demand' added and connected to 'electricity'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")

if not session.es.nodes:
    raise ValueError("The EnergySystem is empty. Please add some components (Buses, Sources, etc.) before solving.")

model = Model(session.es)
# 检查求解状态
solve_res = model.solve(solver_name='cbc')

# 检查是否找到最优解
from pyomo.opt import TerminationCondition
if solve_res.solver.termination_condition != TerminationCondition.optimal:
    print(f"Warning: Solver did not find an optimal solution. Condition: {solve_res.solver.termination_condition}")

try:
    results = model.results()
    session.results = results

    # 保存结果
    results_path = os.path.join(RESULTS_DIR, "results.csv")
    all_sequences = []
    for key, data in results.items():
        if 'sequences' in data:
            df = data['sequences']
            df.columns = [f"{key}->{col}" for col in df.columns]
            all_sequences.append(df)

    if all_sequences:
        results_df = pd.concat(all_sequences, axis=1)
        results_df.to_csv(results_path)
        print(f"Optimization finished. Objective value: {model.objective()}")
        print(f"Results saved to {results_path}")
    else:
        print("Optimization finished, but no sequence results found (check if components are correctly connected).")
except Exception as e:
    print(f"Error during result processing: {str(e)}")
    print("This often happens if the model is too simple or disconnected.")
