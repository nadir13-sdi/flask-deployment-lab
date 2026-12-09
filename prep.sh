#!/bin/bash
set -e

sudo apt update
sudo apt install -y git python3 python3-pip python3-venv curl

mkdir -p ~/apps
python3 -m venv ~/apps/.venv
source ~/apps/.venv/bin/activate
python -m pip install --upgrade pip
pip install -r ~/my-flask-deployment/requirements.txt
deactivate

echo "Preparation OK"
