Project summary

This repository contains a small full-stack example used for DevOps practice and portfolio hosting.

- Backend: a Flask application (`app.py`) that serves a portfolio (Jinja2 templates in `templates/`) and small API endpoints (health checks). It reads configuration (PORT, DEBUG) from the environment and is production-ready using Gunicorn.
- Frontend: a React client scaffold in the `client/` folder. The client can be built and served as static files (the repo also contains a multi-stage Dockerfile for production builds).
- Containerization: Dockerfiles are included for the backend (root `Dockerfile`) and the client (`client/Dockerfile.prod`). A `docker-compose.yml` is provided for local multi-service development.
- Kubernetes: manifests are in the `k8s/` folder (deployments and services for backend, client and a small `static-site` manifest). Use these to deploy to a Kubernetes cluster (Minikube, EKS, etc.).
- Static site: a simple static site lives in `static-site/` and can be served either locally or via Kubernetes as a ConfigMap-mounted site.

Quick pointers:
- Start backend locally: create a venv, install `requirements.txt`, then run `python app.py` (it listens on the PORT env var).
- Build the client (production) inside `client/` with `npm run build` or use the multi-stage Dockerfile to produce a static image.
- Kubernetes manifests are under `k8s/` — update image names or create imagePullSecrets if your registry requires authentication.

This project is intentionally small and focused on demonstrating Flask + React integration, containerization, and Kubernetes deployment patterns.
