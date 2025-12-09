import os
import logging
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Simple in-memory portfolio list. Replace with a DB or data file as needed.
PROJECTS = [
    {
        'title': 'Flask Webapp',
        'description': 'Demo Flask application deployed to EC2.',
        'url': '#'
    },
    {
        'title': 'Automation Scripts',
        'description': 'Utilities for deployment and developer tasks.',
        'url': '#'
    },
    {
        'title': 'Portfolio Site',
        'description': 'This site showcasing projects and contact info.',
        'url': '#'
    }
]


@app.route('/')
def index():
    return render_template('index.html', projects=PROJECTS)


@app.route('/health')
def health():
    return jsonify(status='ok')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/projects')
def projects():
    return render_template('projects.html', projects=PROJECTS)


@app.route('/contact')
def contact():
    return render_template('contact.html')


def get_env_bool(name, default=False):
    val = os.getenv(name)
    if val is None:
        return default
    return val.lower() in ('1', 'true', 'yes', 'on')


if __name__ == "__main__":
    # Read port and debug from environment so the app can run on EC2 publicly
    port = int(os.getenv('PORT', 5000))
    debug = get_env_bool('DEBUG', False)

    # Set up logging to stdout (useful for Docker/EC2 logs)
    logging.basicConfig(level=logging.DEBUG if debug else logging.INFO)
    logger = logging.getLogger('flask-webapp')
    logger.info('Starting flask-webapp on 0.0.0.0:%s (debug=%s)', port, debug)

    # Bind to 0.0.0.0 so EC2 (or any remote host) can access the app publicly
    app.run(host='0.0.0.0', port=port, debug=debug)
