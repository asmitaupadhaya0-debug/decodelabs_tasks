# Import required libraries
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Step 1: Load the Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

print("Dataset loaded successfully!")
print("Total samples:", len(X))
print("Features:", iris.feature_names)
print("Classes:", iris.target_names)

# Step 2: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

# Step 3: Choose the best K using cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scores = {}

for k in range(1, 16):
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('knn', KNeighborsClassifier(n_neighbors=k))
    ])

    score = cross_val_score(
        pipeline, X_train, y_train,
        cv=cv, scoring='accuracy'
    ).mean()

    scores[k] = score

best_k = max(scores, key=scores.get)

print("\nBest K value:", best_k)

# Step 4: Create the classification model
model = Pipeline([
    ('scaler', StandardScaler()),
    ('knn', KNeighborsClassifier(n_neighbors=best_k))
])

# Step 5: Train the model
model.fit(X_train, y_train)

print("\nModel trained successfully!")

# Step 6: Make predictions
predictions = model.predict(X_test)

print("\nPredicted values:", predictions)
print("Actual values:", y_test)

# Step 7: Evaluate the model
accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", accuracy * 100, "%")

# Step 8: Display confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Step 9: Display precision, recall and F1 score
print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=iris.target_names
))

# Step 10: Predict a new flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]

result = model.predict(new_flower)

print("\nNew Flower Prediction:",
      iris.target_names[result[0]])
