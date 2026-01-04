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
if 'bus_elec' in session.buses:
    print("Bus 'bus_elec' already exists.")
else:
    bus = Bus(label='bus_elec')
    session.buses['bus_elec'] = bus
    session.es.add(bus)
    print("Bus 'bus_elec' added successfully.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='source_grid',
    outputs={session.buses['bus_elec']: Flow(variable_costs=0.05)}
)
session.es.add(source)
print("Source 'source_grid' added and connected to 'bus_elec'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
sink = Sink(
    label='demand_elec',
    inputs={session.buses['bus_elec']: Flow(nominal_value=100000.0)}
)
session.es.add(sink)
print("Sink 'demand_elec' added and connected to 'bus_elec'.")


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


date_time_index = pd.date_range('2024-01-01', periods=24, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 24 time steps.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' in session.buses:
    print("Bus 'bus_elec' already exists.")
else:
    bus = Bus(label='bus_elec')
    session.buses['bus_elec'] = bus
    session.es.add(bus)
    print("Bus 'bus_elec' added successfully.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='grid',
    outputs={session.buses['bus_elec']: Flow(variable_costs=0.25)}
)
session.es.add(source)
print("Source 'grid' added and connected to 'bus_elec'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
sink = Sink(
    label='ev_load',
    inputs={session.buses['bus_elec']: Flow(nominal_value=10.0)}
)
session.es.add(sink)
print("Sink 'ev_load' added and connected to 'bus_elec'.")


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
