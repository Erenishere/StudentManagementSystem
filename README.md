# DevOps Assignment 2 — Student Management System
Bahria University Karachi | SEN-429 | Fall 2026 | CLO-2

Student name: Muhammad Adeel Umer | Enrollment: 02-131232-028 | Section: BSE-7B

## Objective and architecture
Implement an automated workflow for a CRUD web application. GitHub stores source; GitHub Actions checks out code, installs dependencies, compiles Python, checks lint, runs tests, builds the Docker image and smoke-tests the container. Ansible configures the local environment. Terraform provisions a Docker network, persistent volume and container. Compose provides the final deployment. SQLite is embedded, so a separate database service is unnecessary. This is a local educational demonstration, not a production system with authentication or CSRF protection.

## Prerequisites
Ubuntu/Debian or WSL2 with Docker Engine and Compose v2, Git, Python 3.12, Terraform and Ansible installed. Ensure Docker is running and your account can access it. Create an empty GitHub repository. Run commands from this project directory unless specified.

## Task 1 — Git and GitHub
Run the following to create meaningful history (do not commit generated caches or credentials):
```sh
git init -b main
git add app.py templates requirements.txt .gitignore
git commit -m 'Implement student CRUD application'
git switch -c development
git add tests requirements-dev.txt .github
git commit -m 'Add automated tests and CI workflow'
git switch -c feature/container-deployment
git add Dockerfile compose.yaml .dockerignore terraform ansible README.md
git commit -m 'Add container deployment and infrastructure automation'
git switch development
git merge --no-ff feature/container-deployment
git switch main
git merge --no-ff development
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
git push -u origin development
git push -u origin feature/container-deployment
git log --all --graph --oneline
```
Evidence: repository URL, branches page and commit graph. Replace the placeholder URL with your own.

## Tasks 2 and 3 — CI, testing and quality
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m compileall -q app.py tests
ruff check app.py tests
python -m pytest -v
```
The workflow is `.github/workflows/ci.yml`. Push to GitHub and open Actions to inspect the job. Python has no separate binary build requirement; compilation checks syntax and the Docker build packages the application. The six tests cover empty listing, creation, update, deletion, invalid input and health endpoint. Capture the actual test output and successful Actions run.

## Task 4 — Docker
```sh
docker build -t student-management:1.0 .
docker run -d --name student-demo -p 127.0.0.1:8080:8000 student-management:1.0
curl --fail http://localhost:8080/health
docker ps
docker rm -f student-demo
docker compose up -d --build --wait
docker compose ps
```
The Dockerfile runs Gunicorn as a non-root user. Compose maps host port 8080 to container port 8000 and stores SQLite data in a named volume. Capture image listing (`docker images`), running containers and Compose status.

## Task 5 — Terraform
Install Terraform using the official HashiCorp installation instructions for your OS. Build the local image first as in Task 4. Terraform uses port 8081 so Compose can remain running.
```sh
cd terraform
terraform init
terraform fmt
terraform validate
terraform plan -out=tfplan
terraform apply tfplan
terraform output
curl --fail http://localhost:8081/health
terraform destroy
cd ..
```
Approve destroy when prompted. Resources: image, isolated network, named volume and container. Inputs: image name and host port. Outputs: URL, network and volume. Destroy removes Terraform-managed data; use only demonstration records. Capture each command's actual output. Do not submit state or plan files containing sensitive data.

## Task 6 — Ansible
```sh
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml --ask-become-pass
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml --ask-become-pass
```
The playbook installs Python venv support, installs application dependencies into an isolated environment and writes the deployment version file. On an unchanged environment, the second run should report changed=0 and failed=0; verify rather than assume. Capture both recaps. Run this before the version update in Task 7.

## Task 7 — Deployment and update
```sh
docker compose up -d --build --wait
```
Open http://localhost:8080. Add a sample student, verify the record appears, edit the program and verify the change, then delete the record and verify its absence. Capture each operation. To demonstrate an updated release, change the page heading in templates/index.html to Student Management System — Updated Release, then run:
```sh
printf 'APP_VERSION=2.0\n' > .env
docker compose up -d --build --wait
docker compose ps
curl --fail http://localhost:8080/health
git add templates/index.html
git commit -m 'Release updated student management interface'
git push origin main
```
Capture the updated browser page showing version 2.0. Existing records should survive redeployment because the named volume is retained. Stop services with `docker compose down` (without -v to preserve data).

## Submission checklist and conclusion
Submit this editable source project, your repository URL, and genuine screenshots for each task. The implementation integrates source control, CI, testing, containerization, infrastructure provisioning, configuration management and deployment. The workflow is designed to improve reproducibility and detect regressions before deployment. Execution evidence from actual runs (tests, Ruff, Git history, Terraform init/validate, browser CRUD screenshots) is in the evidence/ folder and the submission report. GitHub push/Actions screenshot and Docker-host steps are listed in the report, Section 10.
