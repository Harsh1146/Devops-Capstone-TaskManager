# Cloud-Native DevOps Notes Application

*Course:* DevOps and Automation Lab (ENSP461)  
*Institution:* K.R. Mangalam University  
*Faculty Mentor:* Abhishek Tiwari  
*Academic Session:* 2023–2027  

## Team Members
* *Arshia Goswami* — 2301730051
* *Harsh Mehto* — 2301730054
* *Harsh Choudhary* — 2301730034
* *Vineet Yadav* — 2301730053
* *Kshitij Gupta* — 2301730035

---

## Overview
A cloud-native web application built with *Python (Flask), **SQLite, and a responsive **HTML5/CSS3* interface to demonstrate an end-to-end DevOps workflow across source control, automated testing, containerization, CI/CD, Kubernetes orchestration, and Infrastructure as Code (IaC).

### Key Features
* *Session Authentication:* /login and /logout routes using session cookies for authenticated access
* *Notes CRUD:* Create, view, and delete notes (such as AI In Cyber Security, Placement Drive, and Assignment Devops) backed by SQLite with automatic schema initialization (init_db())
* *Health Check & REST API:* /health endpoint returning service status ({'status': 'UP'}) and /api/notes for JSON data retrieval
* *Containerized Runtime:* Packaged in a python:3.11-slim Docker image served by *Gunicorn* on port 5001 (gunicorn -b :5001 app:app)

---

## Project Structure & Toolchain

| Component / Stage | Tool / Technology | Key Files |
| :--- | :--- | :--- |
| Application & UI | Python 3.11, Flask, SQLite, HTML/CSS | app.py, requirements.txt, notes.db |
| Source Control | Git & GitHub | .gitignore, README.md |
| Automated Testing | pytest | test_app.py |
| Containerization | Docker & Docker Compose | Dockerfile, docker-compose.yml |
| CI/CD Pipeline | Jenkins | Jenkinsfile |
| Orchestration | Kubernetes | k8s-deploy.yaml |
| Configuration & IaC | Ansible & Terraform | ansible-playbook.yml, main.tf |

---

## Local Setup & Running the App

1. *Create and activate a virtual environment:*
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
