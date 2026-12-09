#!/bin/bash
set -e

APP_DIR="$HOME/my-flask-deployment"
VENV_DIR="$HOME/apps/.venv"

"$APP_DIR/prep.sh"

pkill -f sample_app.py || true
pkill -f flask_app_login.py || true

cd "$APP_DIR/flask_app"
nohup "$VENV_DIR/bin/python" sample_app.py > "$HOME/app1.log" 2>&1 &

cd "$APP_DIR/flask_app_login"
nohup "$VENV_DIR/bin/python" flask_app_login.py > "$HOME/app2.log" 2>&1 &

sleep 2
ss -tlnp | grep -E '5050|5555'
echo "Deploiement OK"
