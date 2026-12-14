
#!/usr/bin/env bash
set -eu

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate --noinput

# Automatically create the admin account
python manage.py create_admin

python manage.py seed_steam_games
python manage.py collectstatic --no-input
