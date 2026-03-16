# MLOps Hello-World: A Guide

This repository provides a hands-on, introductory guide to a basic MLOps workflow. It's designed for MLOps engineers and developers looking to understand the fundamental principles of operationalizing a machine learning model.

## The MLOps Workflow

This project demonstrates a simple, yet effective, MLOps flow:

```
Code -> CI Pipeline -> Artifacts -> Deployment
  ^          |             |            |
  |__________|_____________|____________|
 (Iterate)
```

1.  **Code & Environment:** The project is structured with Python scripts for training and serving, a `Dockerfile` for containerization, and a `requirements.txt` for reproducible environments.
2.  **Continuous Integration (CI):** On every push to `main`, a GitHub Actions pipeline (`.github/workflows/ci.yml`) automatically:
    *   Checks out the code.
    *   Installs dependencies.
    *   Trains a new version of the model.
    *   Uploads the model (`model.pkl`) and its performance metrics (`metrics.json`) as versioned artifacts.
3.  **Deployment:** The trained model can be served via a REST API using a Flask application (`app.py`), which is containerized with Docker for portability and scalability.

---

## Core Components

*   `train.py`: A script to train a simple scikit-learn model and save it to the `artifacts/` directory.
*   `run_model.py`: A command-line interface to run predictions using the trained model.
*   `app.py`: A Flask web server that exposes a `/predict` endpoint to serve the model over a REST API.
*   `Dockerfile`: Instructions to build a Docker image containing the Flask app and all necessary dependencies. This is key for reproducible deployments.
*   `.github/workflows/ci.yml`: A GitHub Actions workflow that defines the Continuous Integration pipeline.
*   `requirements.txt`: A list of all Python dependencies, ensuring a reproducible environment.

---

## Local Development & Quick Start

### 1. Create and Activate a Virtual Environment

Isolating your project dependencies is a best practice.

**On macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows:**

```powershell
# Using Command Prompt
python -m venv .venv
.venv\Scripts\activate.bat

# Using PowerShell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train the Model

```bash
python train.py
```

This will generate `artifacts/model.pkl` and `artifacts/metrics.json`.

### 4. Run a Prediction from the CLI

```bash
python run_model.py --input "[5.1, 3.5, 1.4, 0.2]"
```

### 5. Run the API Server

```bash
python app.py
```

You can test the API with `curl`:

```bash
curl -X POST "http://127.0.0.1:5002/predict" \
     -H "Content-Type: application/json" \
     -d '{"features":[5.1, 3.5, 1.4, 0.2]}'
```

### 6. Build the Docker Image

```bash
docker build -t hello-mlops .
```
This packages the application into a container, ready for deployment.

### 7. Run the Docker Container

After building the image, you can run it as a container:

```bash
docker run -p 5002:5002 hello-mlops
```

This will start the container and map port `5002` of the container to port `5002` on your local machine. You can then test the API using the same `curl` command as before:

```bash
curl -X POST "http://127.0.0.1:5002/predict" \
     -H "Content-Type: application/json" \
     -d '{"features":[5.1, 3.5, 1.4, 0.2]}'
```

---

## Next Steps & Improvements

This project is a starting point. A more mature MLOps pipeline could include:

*   **Continuous Deployment (CD):** Extend the CI pipeline to automatically deploy the containerized application to a cloud environment (e.g., Kubernetes, AWS App Runner, Google Cloud Run).
*   **Model Registry:** Use a dedicated model registry like MLflow, DVC, or a cloud-native solution to store, version, and manage models and their metadata.
*   **Automated Testing:** Add automated tests for the API endpoint to the CI pipeline to ensure the service is working as expected.
*   **Monitoring:** Implement monitoring for the deployed model to track its performance and detect drift.
*   **Experiment Tracking:** Use a tool like MLflow or Weights & Biases to log parameters, metrics, and artifacts from different training runs.
