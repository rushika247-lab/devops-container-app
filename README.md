
# DevOps Container App

A simple Flask application containerised using Docker as part of my 30-day DevOps Engineering Internship at UpStartInterns.

## Project Overview

This project demonstrates how to package a Python Flask application into a Docker container.

## Technologies Used

- Python 3.12
- Flask
- Docker
- Git and GitHub

## Features

- Flask web application
- Environment variable configuration
- Health check API
- Docker containerisation
- Non-root container execution

## Project Structure

```text
devops-container-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Build and Run

### 1. Build Docker Image

```bash
docker build -t devops-container-app .
```

### 2. Run Docker Container

```bash
docker run -d -p 5000:5000 -e APP_NAME="DevOps Internship Project" -e APP_ENV="Production" --name devops-app devops-container-app
```

## Access Application

http://localhost:5000

## Health Check

http://localhost:5000/health

## Verify Container

```bash
docker ps
```

## Stop Container

```bash
docker stop devops-app
docker rm devops-app
```

## Author

Rushika Gaikwad

DevOps Engineering Intern – UpStartInterns
