# Docker and Kubernetes Application Deployment on AWS

## Project Overview

This project demonstrates how to containerize a Python Flask
web application using Docker and deploy it on a lightweight
Kubernetes cluster hosted on AWS EC2.

The project includes Kubernetes Deployments, Services,
application scaling, health checks, and rolling updates.

## Technologies Used

- Amazon Web Services (AWS)
- Amazon EC2
- Amazon Linux 2023
- Docker
- Python
- Flask
- Kubernetes (K3s)
- Git
- GitHub

## Project Architecture

Python Flask Application
        |
        v
Docker Image
        |
        v
AWS EC2 Instance
        |
        v
K3s Kubernetes Cluster
        |
        v
Kubernetes Deployment
        |
        v
Kubernetes Service (NodePort)
        |
        v
Web Browser

## Implementation Steps

1. Launched an Amazon Linux EC2 instance.
2. Configured Security Group inbound rules.
3. Installed Docker on EC2.
4. Developed a Python Flask application.
5. Created a Dockerfile.
6. Built and tested the Docker image.
7. Installed K3s Kubernetes.
8. Imported the Docker image into K3s.
9. Created Kubernetes Deployment and Service manifests.
10. Deployed the application on Kubernetes.
11. Accessed the application using EC2 Public IP and NodePort.
12. Performed Kubernetes scaling.
13. Implemented a rolling update.

## Docker Commands

Build Docker image:

    docker build -t gayatri-flask-app:v2 .

Run Docker container:

    docker run -d -p 5000:5000 gayatri-flask-app:v2

## Kubernetes Commands

Check nodes:

    sudo k3s kubectl get nodes

Check pods:

    sudo k3s kubectl get pods

Check services:

    sudo k3s kubectl get svc

Apply deployment:

    sudo k3s kubectl apply -f deployment.yaml

Apply service:

    sudo k3s kubectl apply -f service.yaml

Scale application:

    sudo k3s kubectl scale deployment flask-deployment --replicas=2

Check rollout:

    sudo k3s kubectl rollout status deployment/flask-deployment

## Application Access

The application can be accessed using:

    http://EC2-PUBLIC-IP:30080

Note: The EC2 instance must be running, and the Security Group
must allow inbound traffic on port 30080.

## Key Learnings

- Docker containerization
- Kubernetes deployments
- Kubernetes services
- Pod scaling
- Rolling updates
- AWS EC2 administration
- Linux command-line operations
- Git and GitHub version control
