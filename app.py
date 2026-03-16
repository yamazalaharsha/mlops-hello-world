# This script launches a Flask web server to serve the trained machine learning model.
# It provides a '/predict' endpoint that takes feature inputs and returns predictions.

from flask import Flask, request, jsonify
import joblib
import os
from pathlib import Path

# Initialize the Flask application
app = Flask(__name__)

# Define the path to the trained model artifact
MODEL_PATH = Path("artifacts/model.pkl")

# --- Model Loading ---
# For convenience, if the model artifact doesn't exist, this block will trigger
# the training script to create it. In a production scenario, the model
# would typically be downloaded from a model registry.
if not MODEL_PATH.exists():
    import train as _train
    _train.main()

# Load the trained model from the file
model = joblib.load(MODEL_PATH)

# --- API Endpoints ---

@app.route("/health", methods=["GET"])
def health():
    """
    A simple health check endpoint to confirm that the service is running.
    """
    return jsonify({"status": "ok"})

@app.route("/predict", methods=["POST"])
def predict():
    """
    The main prediction endpoint. It expects a JSON payload with a 'features' key.
    The value should be a list of feature values for the model.
    """
    # Get the JSON data from the request
    data = request.get_json()

    # Validate the input payload
    if not data or "features" not in data:
        return jsonify({"error": "Invalid input: send JSON with key 'features'"}), 400
    
    features = data["features"]
    
    try:
        # The model expects a 2D array, so we reshape the input
        # The prediction is then converted to a standard integer for JSON serialization.
        prediction = model.predict([features])
        return jsonify({"prediction": int(prediction[0])})
    except Exception as e:
        # Handle any exceptions during prediction
        return jsonify({"error": str(e)}), 500

# --- Main Application Runner ---
if __name__ == "__main__":
    # Run the Flask app on host 0.0.0.0 to make it accessible from outside the container
    app.run(host="0.0.0.0", port=5002)
