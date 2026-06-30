from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np

# Initialize the simulator
simulator = AerSimulator()

# Create and build the quantum circuit
qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)

# Run the simulation and get the results
job = simulator.run(qc, shots=1000)
result = job.result()

# Extract the counts
counts = result.get_counts()

# Get individual bit counts
zeros = counts.get("0", 0)
ones = counts.get("1", 0)

# Print results and statistical analysis
print("Zeros:", zeros)
print("Ones:", ones)

print("Mean:", np.mean([zeros, ones]))
print("Standard Deviation:", np.std([zeros, ones]))