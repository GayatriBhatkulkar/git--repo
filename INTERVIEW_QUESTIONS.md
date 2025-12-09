Interview questions for the flask-webapp project

Use these questions when reviewing the project, interviewing a candidate, or preparing to discuss the implementation.

1) Project overview
- What is the purpose of this repository? Describe the main components and how they fit together.
- What runtime and frameworks are used for the backend and frontend?

2) Backend (Flask)
- How does the Flask app read configuration? Where are important environment variables defined?
- How would you add a new REST endpoint that returns JSON for a project detail?
- How is the app configured to be production-ready (process manager, WSGI)?
- How would you add authentication for a protected endpoint?
- How would you add database access (e.g., PostgreSQL) and manage migrations?

3) Frontend (React)
- How is the React client organized (entry point, build output, static assets)?
- How do you build the client for production and serve it from the backend or a static file server?
- If you needed client-side routing, which approach would you use and why?
- How would you instrument the frontend for error reporting (Sentry or similar)?

4) Containerization & local dev
- Explain the multi-stage Dockerfile for the client and why it's used.
- How does `docker-compose.yml` help local development?
- What steps are required to build the images and run the full stack locally with Docker Compose?

5) Kubernetes & deployment
- Where are the Kubernetes manifests located and what resources do they create?
- Describe the difference between ClusterIP, NodePort, and LoadBalancer Services and when to use each.
- How would you provide a private image to the cluster (imagePullSecrets)?
- How are readiness and liveness probes configured and why are they important?
- How would you perform a zero-downtime deployment (rolling updates) for a change to the backend?

6) Observability & debugging
- Which logs and metrics would you check if the service returned ERR_EMPTY_RESPONSE?
- How would you troubleshoot an ImagePullBackOff in Kubernetes?
- What health checks would you add to the app and why?

7) Security & best practices
- How would you secure environment variables and secrets in Kubernetes?
- What changes would you make to run the backend as non-root in containers?
- How would you enable HTTPS for the LoadBalancer and where to manage certificates?

8) Testing & quality
- What tests would you write for the Flask app and where would you run them (local/CI)?
- How can you add end-to-end tests that exercise the client and backend together?

9) Scaling & performance
- If the site receives high traffic, what parts of the stack would you scale first and why?
- How would you add caching to reduce backend load for static portfolio pages?

10) Extension / feature design
- Design a small feature: allow visitors to submit contact requests that are stored in a database and emailed to the owner. Outline required code and infra changes.

Use these to drive conversation. For role-specific interviews, pick 8–12 questions across categories that match the candidate's focus (backend, frontend, devops).
