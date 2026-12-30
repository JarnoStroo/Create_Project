# Create_Project: Flask app on Azure with Docker and GitHub Actions

[![CI](https://github.com/JarnoStroo/Create_Project/actions/workflows/ci.yml/badge.svg)](https://github.com/JarnoStroo/Create_Project/actions/workflows/ci.yml)

A small DevOps portfolio project: a Python Flask web app that is tested with pytest, packaged as a Docker image, built and tested automatically by GitHub Actions on every push, and deployed as a container on an Ubuntu virtual machine in Microsoft Azure.

The app itself is intentionally simple. The focus is on the delivery pipeline around it: version control, automated testing, containerisation, CI and cloud hosting.

## Tech stack

| Area | Tooling |
|---|---|
| Application | Python 3.12, Flask |
| Testing | pytest with Flask's test client |
| Containerisation | Docker (`python:3.12-slim` base image) |
| CI | GitHub Actions (install, test, Docker build) |
| Cloud | Azure VM, Ubuntu 24.04 LTS, Sweden Central region |
| Networking and security | Network Security Group with SSH (key-based) and an app port restricted to a single source IP |
| Cost control | Azure budget alert, auto-shutdown schedule, VM deallocated when not in use |

## Endpoints

| Route | Response |
|---|---|
| `/` | Greeting text |
| `/health` | `{"status": "ok"}`, a health check for monitoring and deployment checks |
| `/about` | `{"naam": "Create_Project", "versie": "1.0"}` |

## Architecture

```mermaid
flowchart LR
    Dev["Developer (MacBook)"] -- git push --> GH["GitHub repository"]
    GH -- triggers --> CI["GitHub Actions CI<br/>pip install, pytest, docker build"]
    Dev -- SSH (key-based) --> VM
    subgraph Azure["Azure, Sweden Central"]
        NSG["Network Security Group<br/>22 (SSH), 5000 (app, own IP only)"] --> VM["Ubuntu 24.04 VM"]
        VM --> C["Docker container<br/>Flask app on port 5000"]
    end
    User["Browser"] -- HTTP :5000 --> NSG
```
## Screenshots
![Flask app running on Azure](docs/app-home.png)
![/about endpoint](docs/app-about.png)
![Green CI runs in GitHub Actions](docs/ci-runs.png)
![Azure resource group](docs/azure-resources.png)

## Run locally

```bash
git clone https://github.com/JarnoStroo/Create_Project.git
cd Create_Project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py          # http://localhost:5000
pytest                 # run the tests
```

## Run with Docker

```bash
docker build -t create-project .
docker run -d --restart unless-stopped -p 5000:5000 create-project
curl localhost:5000/health
```

The Dockerfile copies `requirements.txt` and installs dependencies before copying the rest of the code, so Docker's layer cache skips the install step when only application code changes.

## Continuous integration

The workflow in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on every push to `main` and on every pull request:

1. Check out the code.
2. Set up Python 3.12.
3. Install dependencies from `requirements.txt`.
4. Run the test suite with `pytest`.
5. Build the Docker image to prove the container still builds.

A failing test or a broken Dockerfile turns the build red before anything is deployed.

## Deployment on Azure

- Ubuntu 24.04 LTS VM (B-series, burstable) in Sweden Central, inside its own resource group.
- Login only with an SSH key (ed25519), no passwords.
- Docker Engine installed on the VM; the app runs as a container with `--restart unless-stopped`, so it comes back automatically after a reboot.
- An inbound NSG rule opens port 5000 for one source IP only.
- Auto-shutdown every night and a budget alert keep the Azure for Students credit under control.

Deployment is currently done by hand (`git pull`, `docker build`, `docker run`); automating this is the next step on the roadmap.

"The Azure resources were removed after the project to save costs; screenshots above show the running setup."

## What I learned

- Setting up and securing a Linux VM in Azure: resource groups, VM sizing, NSG rules, SSH keys and cost management.
- Writing a small Flask API with a health-check endpoint and testing it with pytest.
- Writing a Dockerfile, understanding images versus containers, layer caching, port mapping and restart policies.
- Building a CI pipeline in GitHub Actions and using it as a safety net before deploying.
- Debugging along the way: case-sensitive SSH users, Docker build context, stale containers after an update.

## Roadmap

- [x] Flask app with tests
- [x] Docker image, running locally and on an Azure VM
- [x] CI with GitHub Actions
- [ ] CD: push the image to GitHub Container Registry (GHCR) and deploy to the VM over SSH using GitHub Secrets (in progress)
- [ ] Linting step (for example flake8 or ruff) in the CI pipeline
- [ ] Optional: Infrastructure as Code (Bicep or Terraform) for the Azure resources

## Author

Jarno Stroo, part-time Associate degree ICT student at Zuyd Hogeschool, focusing on DevOps.
[LinkedIn](https://www.linkedin.com/in/jarno-stroo-89778041b/) · [GitHub](https://github.com/JarnoStroo)
