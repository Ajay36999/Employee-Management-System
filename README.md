# Employee Management System

A beginner-friendly Python Flask web application. It lets a user add and delete employee records. Data is stored in SQLite.

## Requirements

- Python 3.10 or newer
- Docker (optional, for container deployment)

## Run locally

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. Health endpoint: http://127.0.0.1:5000/health

## Run tests

```bash
pip install pytest
pytest -q
```

## Run with Docker

```bash
docker build -t employee-management:1.0 .
docker run --rm -p 5000:5000 \
  -e SECRET_KEY='replace-with-a-long-random-value' \
  -v employee-data:/data \
  -e DATABASE_PATH=/data/employees.db \
  employee-management:1.0
```

Open http://localhost:5000.

## GitHub

```bash
git init
git add .
git commit -m "Initial employee management application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/employee-management.git
git push -u origin main
```

Create a Jenkins Pipeline job pointing to this repository and select `Jenkinsfile`.

## CI/CD pipeline included

The Jenkinsfile checks out the repository, installs dependencies, runs pytest, builds a Docker image, and scans it with Trivy.

The Jenkins agent must have Python 3, Docker, Trivy, and the Jenkins Workspace Cleanup plugin available. The Jenkins agent's user must be permitted to run Docker commands.

## AWS deployment outline

A typical AWS container deployment is:

1. Create an ECR repository.
2. Configure Jenkins with an IAM role or securely stored AWS credentials. Never put access keys in source code.
3. Authenticate Docker to ECR, tag the image, and push it.
4. Deploy the image to ECS (or another approved runtime).
5. Configure task roles, security groups, HTTPS through a load balancer, logs, health checks, and monitoring.
6. Use a persistent database service/storage for production. The SQLite database in this demo is intended for learning, not a multi-instance production deployment.

The Jenkinsfile intentionally stops before pushing to AWS because the correct deployment commands depend on your AWS account, region, ECR repository, and ECS/EC2 setup. Do not paste credentials into the Jenkinsfile.

## Security notes

- Run the container as a non-root user.
- Keep secrets outside source code; use Jenkins Credentials and AWS Secrets Manager.
- Restrict inbound traffic with security groups; expose HTTPS publicly, not the application container port directly where possible.
- Scan source and container images; review findings before release.
- Use least-privilege IAM roles.
- Set a strong SECRET_KEY in the runtime environment.
- Add CSRF protection and authentication before exposing an employee system to real users.

## Project limitations

This is a learning/demo application, not a production HR system. It has no login, roles, CSRF protection, audit trail, or production database.
