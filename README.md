
# Advanced ML CI/CD Pipeline

## Project Overview

This project implements an automated CI/CD pipeline for an ONNX sentiment analysis application.

The application uses FastAPI to serve predictions and ONNX Runtime to execute the machine learning model.

## Technologies

- Python
- FastAPI
- ONNX Runtime
- Docker
- GitHub Actions
- Pytest
- Kubernetes
- Terraform
- Google Cloud Platform

## Prerequisites

- Python 3.11
- Docker
- Git
- GitHub account
- Google Cloud account

## Installation

Create a virtual environment:

    python -m venv venv

Activate it on Windows:

    venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

Generate the ONNX model:

    python model/build_model.py

## Run the Application

    uvicorn app.main:app --reload

Open:

    http://127.0.0.1:8000/docs

## Run Tests

    python -m pytest -v

## Docker

Build:

    docker build -t advanced-ml-cd .

Run:

    docker run -p 8000:8000 advanced-ml-cd

## CI/CD

GitHub Actions automatically:

1. Installs dependencies.
2. Generates the ONNX model.
3. Validates the ONNX model.
4. Executes automated tests.
5. Builds the Docker image.
6. Tests the running container.

## Kubernetes

Kubernetes manages application deployment, availability and scaling.

The Horizontal Pod Autoscaler adjusts replicas based on CPU utilization.

## Infrastructure as Code

Terraform provisions Google Kubernetes Engine and Artifact Registry.

## Model Limitation

The included ONNX model is a simple keyword-based demonstration model, not a production-trained sentiment analysis model.
# advanced-ml-cd
Advanced ML CI/CD Pipeline
