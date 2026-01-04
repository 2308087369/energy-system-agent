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
sink = Sink(
    label='ev_charging',
    inputs={session.buses['bus_elec']: Flow(nominal_value=10.0)}
)
session.es.add(sink)
print("Sink 'ev_charging' added and connected to 'bus_elec'.")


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


date_time_index = pd.date_range('2024-01-01', periods=24, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 24 time steps.")


date_time_index = pd.date_range('2024-01-01', periods=24, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 24 time steps.")


date_time_index = pd.date_range('2024-01-01', periods=24, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 24 time steps.")


date_time_index = pd.date_range('2024-01-01', periods=24, freq='H')
session.es = EnergySystem(timeindex=date_time_index, infer_last_interval=True)
session.buses = {}
print(f"EnergySystem initialized with 24 time steps.")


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
if 'bus_heat' in session.buses:
    print("Bus 'bus_heat' already exists.")
else:
    bus = Bus(label='bus_heat')
    session.buses['bus_heat'] = bus
    session.es.add(bus)
    print("Bus 'bus_heat' added successfully.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='source_pv',
    outputs={session.buses['bus_elec']: Flow(variable_costs=0.0, nominal_value=100.0)}
)
session.es.add(source)
print("Source 'source_pv' added and connected to 'bus_elec'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_heat' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
source = Source(
    label='source_solar_thermal',
    outputs={session.buses['bus_heat']: Flow(variable_costs=0.0, nominal_value=50.0)}
)
session.es.add(source)
print("Source 'source_solar_thermal' added and connected to 'bus_heat'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses or 'bus_heat' not in session.buses:
    raise ValueError(f"One or both buses ({input_bus}, {output_bus}) not found.")
converter = Converter(
    label='converter_electric_heater',
    inputs={session.buses['bus_elec']: Flow()},
    outputs={session.buses['bus_heat']: Flow()},
    conversion_factors={session.buses['bus_heat']: 0.95}
)
session.es.add(converter)
print("Converter 'converter_electric_heater' added ({input_bus} -> {output_bus}).")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_elec' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
sink = Sink(
    label='sink_elec_demand',
    inputs={session.buses['bus_elec']: Flow(nominal_value=80.0)}
)
session.es.add(sink)
print("Sink 'sink_elec_demand' added and connected to 'bus_elec'.")


if session.es is None:
    raise ValueError("EnergySystem not initialized. Please call init_energy_system first.")
if 'bus_heat' not in session.buses:
    raise ValueError(f"Bus '{bus_label}' not found. Please add the bus first.")
sink = Sink(
    label='sink_heat_demand',
    inputs={session.buses['bus_heat']: Flow(nominal_value=40.0)}
)
session.es.add(sink)
print("Sink 'sink_heat_demand' added and connected to 'bus_heat'.")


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
