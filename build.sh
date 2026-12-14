#!/usr/bin/env bash
set -eu

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate --noinput
python manage.py seed_steam_games
python manage.py collectstatic --no-input
