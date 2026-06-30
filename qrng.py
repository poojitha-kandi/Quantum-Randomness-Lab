from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Initialize the simulator
simulator = AerSimulator()

# Create a Quantum Circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Put the qubit into a superposition state (Hadamard gate)
qc.h(0)

# Measure the qubit into the classical bit
qc.measure(0, 0)

# Run the experiment on the simulator
job = simulator.run(qc, shots=1000)
result = job.result()

# Get and print the counts
counts = result.get_counts()
print("Quantum Random Numbers:")
print(counts)