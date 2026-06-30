from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Initialize the simulator
simulator = AerSimulator()

# Create a Quantum Circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Put the qubit into a superposition state and measure it
qc.h(0)
qc.measure(0, 0)

# Run the simulation and get the results
job = simulator.run(qc, shots=1000)
result = job.result()

# Extract the counts
counts = result.get_counts()

# Plot and display the histogram
plot_histogram(counts)
plt.show()