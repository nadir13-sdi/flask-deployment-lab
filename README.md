# Automated Deployment of Flask Applications

Dépôt contenant les deux applications web Flask déployées en environnement Linux (Cisco Modeling Labs) via **Python `venv`** puis **Docker / Docker Compose**, exposées à travers un routeur Cisco IOS configuré en **Static PAT**.

## Architecture du projet

```text
flask-deployment-lab/
├── README.md                 # Guide d'installation et de déploiement
├── requirements.txt          # Dépendances Python (Flask, pyopenssl)
├── prep.sh                   # Script de préparation de l'environnement venv
├── deploy.sh                 # Script de déploiement automatisé (venv)
├── docker-compose.yml        # Orchestration des conteneurs Docker et ports
├── flask_app/                # Application 1 : Client IP Viewer (HTTP)
│   ├── Dockerfile
│   ├── sample_app.py
│   ├── static/style.css
│   └── templates/index.html
└── flask_app_login/          # Application 2 : Authentification & Admin SQLite (HTTPS)
    ├── Dockerfile
    ├── flask_app_login.py
    ├── static/style.css
    └── templates/
        ├── index.html
        ├── login.html
        ├── signup.html
        ├── account.html
        ├── map.html
        └── time.html
