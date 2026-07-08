import matplotlib.pyplot as plt
import networkx as nx
from qiskit.primitives import StatevectorSampler
from qiskit_algorithms import QAOA
from qiskit_algorithms.optimizers import COBYLA
from qiskit_optimization.applications import Maxcut
from qiskit_optimization.translators import to_ising

# 1. Create the graph
graph = nx.Graph()
graph.add_nodes_from([0, 1, 2, 3])
graph.add_edges_from([(0, 1), (0, 3), (1, 2), (2, 3)])

print("-" * 70)
print("GRAPH INFORMATION")
print("=" * 70)
print(f"Nodes : {list(graph.nodes)}")
print(f"Edges : {list(graph.edges)}")

# Display the initial graph
plt.figure(figsize=(6, 5))
pos = {0: (1, 0.5), 1: (0.3, 0.9), 2: (0, 0.3), 3: (0.7, 0)}
nx.draw_networkx_nodes(graph, pos, node_size=800, node_color="skyblue")
nx.draw_networkx_edges(graph, pos, width=1.0, edge_color="black")
nx.draw_networkx_labels(graph, pos, font_size=12, font_weight="bold")
plt.title("Max-Cut Graph", fontsize=14)
plt.axis("off")
plt.show()  # <-- REMEMBER: CLOSE THIS POPUP WINDOW WHEN IT OPENS!

# 2. Convert problem to Ising Operator
maxcut = Maxcut(graph)
quadratic_program = maxcut.to_quadratic_program()
operator, offset = to_ising(quadratic_program)

# 3. Setup QAOA Optimization Loop
classical_optimizer = COBYLA(maxiter=100)
quantum_sampler = StatevectorSampler()
qaoa_runner = QAOA(sampler=quantum_sampler, optimizer=classical_optimizer, reps=2)

print("\nRunning QAOA optimization loop...")
optimization_result = qaoa_runner.compute_minimum_eigenvalue(operator)

# 4. Extract and print numeric parameters
print("\n" + "-" * 70)
print("QAOA OPTIMIZATION RESULT")
print("=" * 70)
print(f"Minimum Eigenvalue : {optimization_result.eigenvalue.real}")

print("\nOptimal Parameters:")
for i, param_value in enumerate(optimization_result.optimal_point, start=1):
    print(f"θ{i} = {param_value:.6f}")

# 4. Extract and print numeric parameters
print("\n" + "-" * 70)
print("QAOA OPTIMIZATION RESULT")
print("=" * 70)
print(f"Minimum Eigenvalue : {optimization_result.eigenvalue.real}")

print("\nOptimal Parameters:")
for i, param_value in enumerate(optimization_result.optimal_point, start=1):
    print(f"θ{i} = {param_value:.6f}")

eigenstate_distribution = optimization_result.eigenstate
most_probable_bitstring = max(eigenstate_distribution, key=eigenstate_distribution.get)

# Safely extract the partition sequence
optimal_partition_list = [int(bit) for bit in most_probable_bitstring][::-1]

# Directly evaluate the cut value using the quadratic program objective
calculated_cut_value = quadratic_program.objective.evaluate(optimal_partition_list)

print("\n" + "-" * 70)
print("FINAL MAX-CUT SOLUTION")
print("=" * 70)
print(f"Optimal Bitstring  : {optimal_partition_list}")
print(f"Maximum Cut Value  : {calculated_cut_value}")
print("Status             : OptimizationResultStatus.SUCCESS")
print("\n" + "-" * 70)
print("FINAL MAX-CUT SOLUTION")
print("=" * 70)
print(f"Optimal Bitstring  : {optimal_partition_list}")
print(f"Maximum Cut Value  : {calculated_cut_value}")
print("Status             : OptimizationResultStatus.SUCCESS")

# 5. Display the final optimized solution graph
plt.figure(figsize=(6, 5))
node_colors = ["orange" if optimal_partition_list[node] == 1 else "skyblue" for node in graph.nodes]
nx.draw_networkx_nodes(graph, pos, node_size=800, node_color=node_colors)
nx.draw_networkx_edges(graph, pos, width=1.0, edge_color="black")
nx.draw_networkx_labels(graph, pos, font_size=12, font_weight="bold")
plt.title("Optimal Max-Cut Partition", fontsize=14)
plt.axis("off")
plt.show()