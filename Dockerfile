# Use an official Python runtime as a parent image.
# The 'slim' variant is a good choice as it's smaller than the full image.
FROM python:3.12-slim

# Set the working directory in the container to /app.
# This is where the application code will live.
WORKDIR /app

# Copy the requirements.txt file first.
# This is a Docker best practice. Since this file changes less often than the
# source code, this allows Docker to cache the dependency installation step.
COPY requirements.txt .

# Upgrade pip and install the Python dependencies.
RUN python -m pip install --upgrade pip
RUN python -m pip install -r requirements.txt

# Copy the rest of the application's source code into the container at /app.
COPY . . 

# Expose port 5002. This makes the port available to the host machine.
# The Flask app in app.py runs on this port.
EXPOSE 5002

# Define the command to run the application.
# This will be executed when the container starts.
CMD ["python", "app.py"]
