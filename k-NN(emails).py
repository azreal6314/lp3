import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
df = pd.read_csv('emails.csv')

print("Dataset:")
print(df.head())

print("\nDataset Shape:", df.shape)

# Remove unnecessary Email No. column
df = df.drop('Email No.', axis=1)

# Separate features and target
X = df.drop('Prediction', axis=1)
y = df['Prediction']

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Initialize models
knn = KNeighborsClassifier(n_neighbors=5)
svm = SVC(kernel='linear')

# Train models
knn.fit(X_train, y_train)
svm.fit(X_train, y_train)

# Predictions
knn_pred = knn.predict(X_test)
svm_pred = svm.predict(X_test)

# Evaluate KNN
print("\n========== KNN RESULTS ==========")

print("Accuracy:", accuracy_score(y_test, knn_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, knn_pred))
print("Classification Report:\n",
      classification_report(y_test, knn_pred))

# Evaluate SVM
print("\n========== SVM RESULTS ==========")

print("Accuracy:", accuracy_score(y_test, svm_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, svm_pred))
print("Classification Report:\n",
      classification_report(y_test, svm_pred))

# Compare model accuracy
knn_accuracy = accuracy_score(y_test, knn_pred)
svm_accuracy = accuracy_score(y_test, svm_pred)

print("\n========== MODEL COMPARISON ==========")
print("KNN Accuracy:", knn_accuracy)
print("SVM Accuracy:", svm_accuracy)

if knn_accuracy > svm_accuracy:
    print("KNN performs better.")
elif svm_accuracy > knn_accuracy:
    print("SVM performs better.")
else:
    print("Both models perform equally.")

# Plot confusion matrices
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.heatmap(confusion_matrix(y_test, knn_pred),
            annot=True, fmt='d', cmap='Blues', ax=axes[0])

axes[0].set_title('KNN Confusion Matrix')
axes[0].set_xlabel('Predicted')
axes[0].set_ylabel('Actual')

sns.heatmap(confusion_matrix(y_test, svm_pred),
            annot=True, fmt='d', cmap='Greens', ax=axes[1])

axes[1].set_title('SVM Confusion Matrix')
axes[1].set_xlabel('Predicted')
axes[1].set_ylabel('Actual')

plt.tight_layout()
plt.show()

# Accuracy comparison graph
plt.figure(figsize=(6, 4))

plt.bar(['KNN', 'SVM'], [knn_accuracy, svm_accuracy])

plt.title('KNN vs SVM Accuracy')
plt.ylabel('Accuracy')
plt.show()