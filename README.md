# flask-webapp
DevOps practice

## Deploying to AWS EC2 (make app publicly accessible)

1. Launch an EC2 instance (Amazon Linux 2 or Ubuntu). Make sure the Security Group allows inbound traffic on the port you choose (commonly 80 for HTTP or 5000 for testing).

2. SSH into the instance and install Python 3 and pip. Example for Ubuntu:

```powershell
sudo apt update; sudo apt install -y python3 python3-venv python3-pip
```

3. Copy the project to the instance (git clone or scp). Then create a virtualenv and install requirements:

```powershell
python3 -m venv venv; .\venv\Scripts\activate; pip install -r requirements.txt
```

4. Run for testing (binds to 0.0.0.0 so the instance is reachable):

```powershell
# quick test (not for production)
export PORT=5000; export DEBUG=true; python app.py
```

On Windows/PowerShell use `$env:PORT=5000; $env:DEBUG=true; python app.py`.

5. Production: use gunicorn and (optionally) a process manager like systemd. Example:

```powershell
# run with 4 workers and bind to port 80
# you will need sudo to bind to port 80 or use a reverse proxy (nginx)
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

6. Security Group reminder: open the chosen port (80 or 8000/5000) to 0.0.0.0/0 if you want the app publicly accessible. For production, restrict or use a load balancer and HTTPS.

7. Optional: set up an nginx reverse proxy, obtain an SSL certificate (Let's Encrypt), and run the app behind nginx for improved security and performance.

That's it — the app is configured to read PORT and DEBUG from the environment and binds to 0.0.0.0 so it can be accessed publicly on EC2.

## Portfolio site

This repository now includes a small portfolio website for Gayatri Bhatkulkar served by the same Flask app.

Pages:
- / (home)
- /about
- /projects
- /contact

Run locally:

```powershell
python -m venv venv; .\venv\Scripts\activate; pip install -r requirements.txt
$env:PORT=5000; $env:DEBUG=true; python app.py
```

Or in production, run with gunicorn:

```powershell
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

