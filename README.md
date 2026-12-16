# Automated Deployment of Flask Applications

Dépôt contenant les deux applications web Flask déployées en environnement Linux (Cisco Modeling Labs) via **Python `venv`** puis **Docker / Docker Compose**, exposées à travers un routeur Cisco IOS configuré en **Static PAT**.

## Architecture du projet

- `README.md` : Guide d'installation et de déploiement
- `requirements.txt` : Dépendances Python (`Flask`, `pyopenssl`)
- `prep.sh` : Script de préparation de l'environnement `venv`
- `deploy.sh` : Script de déploiement automatisé (`venv`)
- `docker-compose.yml` : Orchestration des conteneurs Docker et ports
- `flask_app/` : Application 1 — Client IP Viewer (HTTP, port `5050`) (`Dockerfile`, `sample_app.py`, `static/style.css`, `templates/index.html`)
- `flask_app_login/` : Application 2 — Authentification & Admin SQLite (HTTPS, port `5555`) (`Dockerfile`, `flask_app_login.py`, `static/style.css`, `templates/`)

---

## 1. Déploiement avec Python (`venv`)

### Prérequis
- Python 3 (`python3`, `python3-venv`, `pip`)
- Git

### Installation et démarrage automatisés
    git clone https://github.com/nadir13-sdi/flask-deployment-lab.git
    cd flask-deployment-lab
    chmod +x prep.sh deploy.sh
    ./prep.sh
    ./deploy.sh

### Installation et démarrage manuels
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

    nohup python3 flask_app/sample_app.py > app1.log 2>&1 &
    nohup python3 flask_app_login/flask_app_login.py > app2.log 2>&1 &

### Vérification des processus et ports
    ss -tlnp | grep -E '5050|5555'

---

## 2. Déploiement avec Docker

### Prérequis
- Docker Engine et Docker Compose (`docker compose`)

### Construction et démarrage des conteneurs
    sudo docker compose up -d --build

### Commandes d'administration et de diagnostic
    sudo docker ps
    sudo docker port flask_sample_app
    sudo docker port flask_login_app
    sudo docker logs --tail 20 flask_sample_app
    sudo docker logs --tail 20 flask_login_app
    sudo docker stop flask_sample_app
    sudo docker start flask_sample_app
    sudo docker compose down

---

## 3. Architecture réseau et accès externe (Static PAT)

| Application | Méthode | URL externe (Client) | Règle Static PAT (`router-1`) | Port Docker (`ubuntu-te`) |
| :--- | :--- | :--- | :--- | :--- |
| **App 1** (`sample_app`) | Python `venv` | `http://10.10.20.1:50505` | `10.10.20.1:50505` → `10.123.0.254:5050` | — |
| **App 1** (`flask_sample_app`) | Docker | `http://10.10.20.1:50506` | `10.10.20.1:50506` → `10.123.0.254:5051` | `5051` → `5050` |
| **App 2** (`flask_app_login`) | Python `venv` | `https://10.10.20.1:5555` | `10.10.20.1:5555` → `10.123.0.254:5555` | — |
| **App 2** (`flask_login_app`) | Docker | `https://10.10.20.1:5556` | `10.10.20.1:5556` → `10.123.0.254:5556` | `5556` → `5555` |