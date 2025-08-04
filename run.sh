#!/bin/bash

# SparkVibe Travel - Run Script
# This script sets up the environment and runs the travel price finder application

echo "Starting SparkVibe Travel Application..."
echo "Timestamp: $(date)"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements (commented out to avoid repeated installations)
# echo "Installing requirements..."
# pip install -r requirements.txt

# Run the Streamlit application
echo "Starting Streamlit application..."
echo "Timestamp: $(date)"
streamlit run main.py --server.port 8501 --server.address localhost

echo "Timestamp: $(date)"
echo "SparkVibe Travel application stopped."
