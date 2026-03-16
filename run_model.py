#!/usr/bin/env python3
"""
This script provides a command-line interface (CLI) to run predictions
using the trained model artifact. It's useful for testing the model locally
or for batch inference scenarios.

Usage:
    python run_model.py --input "[5.1, 3.5, 1.4, 0.2]"
"""

import argparse
import json
from pathlib import Path
import numpy as np
import joblib

# Define the path to the model artifact
MODEL_PATH = Path("artifacts/model.pkl")

def load_model():
    """Loads the model from the specified path."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")
    return joblib.load(MODEL_PATH)

def main():
    """Main function to parse arguments and run prediction."""
    
    # --- Argument Parsing ---
    # Sets up the command-line argument parser to accept the input features.
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True,
                        help="Feature list as a JSON string. Example: \"[5.1,3.5,1.4,0.2]\"")
    args = parser.parse_args()

    # --- Input Processing ---
    # The input string is parsed as JSON into a Python list.
    try:
        features = json.loads(args.input)
    except json.JSONDecodeError:
        raise ValueError("Invalid input. Use a JSON list, e.g., --input \"[5.1,3.5,1.4,0.2]\"")

    # The features are converted to a NumPy array and reshaped for the model.
    X = np.array(features).reshape(1, -1)

    # --- Prediction ---
    # Load the model and make a prediction.
    model = load_model()
    pred = model.predict(X)

    # Print the prediction as a JSON object to standard output.
    print(json.dumps({"prediction": pred.tolist()}))

if __name__ == "__main__":
    main()
