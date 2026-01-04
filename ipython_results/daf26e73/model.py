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

date_time_index = pd.date_range('2024-01-01', periods=3, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 3 time steps.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_microgrid' in session.buses:
    print("Bus 'bus_microgrid' already exists.")
else:
    bus = Bus(label='bus_microgrid')
    session.buses['bus_microgrid'] = bus
    session.es.add(bus)
    print("Bus 'bus_microgrid' added successfully.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_microgrid' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='diesel',
    outputs={session.buses['bus_microgrid']: Flow(variable_costs=0.5, nominal_value=100.0)}
)
session.es.add(source)
print("Source 'diesel' added and connected to 'bus_microgrid'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_microgrid' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='grid',
    outputs={session.buses['bus_microgrid']: Flow(variable_costs=0.2)}
)
session.es.add(source)
print("Source 'grid' added and connected to 'bus_microgrid'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_microgrid' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
sink = Sink(
    label='load',
    inputs={session.buses['bus_microgrid']: Flow(nominal_value=80.0, fix=[0.3, 0.8, 0.2])}
)
session.es.add(sink)
print("Sink 'load' added and connected to 'bus_microgrid'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")

if not session.es.nodes:
    raise ValueError("The EnergySystem is empty. Please add some components before solving.")

model = Model(session.es)
solve_res = model.solve(solver_name='cbc')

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
            df.columns = [f"{key}->{col}" for col in df.columns]
            all_sequences.append(df)

    if all_sequences:
        results_df = pd.concat(all_sequences, axis=1)
        results_df.to_csv(results_path)
        msg = f"Optimization finished. Objective value: {model.objective()}. Results saved to {results_path}"
        print(msg)
    else:
        print("Optimization finished, but no sequence results found.")
except Exception as e:
    print(f"Error during result processing: {str(e)}")
