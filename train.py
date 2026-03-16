"""
This script trains a simple Logistic Regression model on the Iris dataset.

It demonstrates the basic steps of a training pipeline:
1. Load data
2. Split data into training and testing sets
3. Train a model
4. Save the trained model and its performance metrics as artifacts.
"""

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import joblib
import os
import json

def main():
    """Main function to run the training pipeline."""
    
    # --- 1. Load Data ---
    # The Iris dataset is a classic dataset in machine learning, included with scikit-learn.
    iris = load_iris()
    X, y = iris.data, iris.target

    # --- 2. Split Data ---
    # The data is split into a training set and a testing set.
    # The model is trained on the training set and evaluated on the testing set.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # --- 3. Train Model ---
    # A simple Logistic Regression model is instantiated and trained.
    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)

    # --- 4. Save Artifacts ---
    # The trained model and its metrics are saved to the 'artifacts' directory.
    # In a real-world MLOps pipeline, these artifacts would be versioned and stored
    # in a model registry or an artifact store like S3 or GCS.
    
    os.makedirs("artifacts", exist_ok=True)
    
    # Save the model object to a file using joblib.
    model_path = os.path.join("artifacts", "model.pkl")
    joblib.dump(model, model_path)

    # Calculate accuracy on the test set and save it as a JSON metric file.
    acc = model.score(X_test, y_test)
    metrics = {"accuracy": float(acc)}
    with open(os.path.join("artifacts", "metrics.json"), "w") as f:
        json.dump(metrics, f)

    print(f"Saved model to {model_path}")
    print(f"Test accuracy: {acc:.4f}")

if __name__ == "__main__":
    main()
