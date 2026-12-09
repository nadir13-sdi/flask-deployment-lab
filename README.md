# Automated Deployment of Flask Applications

Dépôt contenant les deux applications Flask déployées avec Python `venv` puis Docker :
- `flask_app/` (`sample_app.py`) : Application web affichant l'adresse IP du client (port 5050).
- `flask_app_login/` (`flask_app_login.py`) : Service d'authentification HTTPS avec SQLite (port 5555).

## Installation manuelle (venv)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 flask_app/sample_app.py
*(Note: If `flask-app` or `PythonExperiments` contain a hidden `.git` folder, delete it before running your own `git init` to avoid issues with submodules: `rm -rf ~/my-flask-deployment/flask_app/.git ~/my-flask-deployment/flask_app_login/.git`).*

Initialize the repository and push everything to GitHub:

```bash
git config --global user.name "nadir13-sdi"
git config --global user.email "nadir@example.com"
git init
git branch -M main
git add .
git commit -m "Initial commit: flask_app, flask_app_login, requirements.txt and README"
git remote add origin https://github.com/nadir13-sdi/flask-deployment-lab.git
git push -u origin main
```
