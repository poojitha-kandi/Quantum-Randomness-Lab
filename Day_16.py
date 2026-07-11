import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay

from qiskit.circuit.library import ZZFeatureMap, RealAmplitudes
from qiskit.primitives import StatevectorSampler
from qiskit_algorithms.optimizers import COBYLA
from qiskit_machine_learning.algorithms.classifiers import VQC

# =====================================================================
# STEP 1: LOAD DATASET & PREPROCESSING
# =====================================================================
iris = load_iris()
X = iris.data
y = iris.target

print(f"Dataset Shape: {X.shape}")

# Feature Scaling
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Dimensionality Reduction to 2 features matching quantum width
pca = PCA(n_components=2)
X = pca.fit_transform(X)
print(f"Reduced Shape: {X.shape}")

# Stratified split to simulate the 30-sample testing baseline
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=30, random_state=42, stratify=y
)

# =====================================================================
# STEP 2: DEFINE QUANTUM CIRCUITS & VARIATIONAL ANSATZ
# =====================================================================
num_qubits = 2
feature_map = ZZFeatureMap(feature_dimension=num_qubits, reps=1)
ansatz = RealAmplitudes(num_qubits=num_qubits, reps=2)

print("\n--- Feature Map ---")
print(feature_map.draw(output='text'))

print("\n--- Ansatz Circuit ---")
print(ansatz.draw(output='text'))

# =====================================================================
# STEP 3: CONFIGURE AND TRAIN THE VARIATIONAL QUANTUM CLASSIFIER
# =====================================================================
optimizer = COBYLA(maxiter=40)
sampler = StatevectorSampler()

vqc = VQC(
    feature_map=feature_map,
    ansatz=ansatz,
    optimizer=optimizer,
    sampler=sampler
)

print("\nTraining...")
vqc.fit(X_train, y_train)
print("Training Complete!")

# =====================================================================
# STEP 4: PREDICT AND METRICS EVALUATION
# =====================================================================
predictions = vqc.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
print(f"\nAccuracy: {accuracy}")

print("\nClassification Report:")
print(classification_report(y_test, predictions, target_names=iris.target_names))

# Render Confusion Matrix Display Popup
display = ConfusionMatrixDisplay.from_predictions(
    y_test, 
    predictions, 
    display_labels=iris.target_names, 
    cmap=plt.cm.Blues
)
plt.title("Iris Class Prediction Results")
plt.show()