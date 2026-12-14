# Deployment

GameVault is a Django application. GitHub stores the source code; the live site must run on a host that supports Python/Django. GitHub Pages only serves static sites and cannot run this application's server-side code.

## Production environment

Connect a Django-capable host to this repository and configure:

- `DJANGO_SECRET_KEY`: a new, random secret stored in the host's secret manager.
- `DJANGO_DEBUG`: `False`.
- `DJANGO_ALLOWED_HOSTS`: the live hostname, without `https://`.
- `CSRF_TRUSTED_ORIGINS`: the live origin, including `https://`.
- `DATABASE_URL`: a persistent PostgreSQL connection URL.

For Render, the app also reads `RENDER_EXTERNAL_HOSTNAME` and adds that hostname and its HTTPS origin automatically.

## Temporary Render presentation deploy

The repository includes `render.yaml` for a free Render preview. From Render's dashboard, create a **New Blueprint Instance** and connect `Drei110721/Game-Vault` on the `main` branch. The Blueprint provisions the Django web service and PostgreSQL database in Singapore, generates the Django secret, and deploys the app. Render shows the public `.onrender.com` URL when the deploy completes.

This is for a short presentation preview. Render's free web service can sleep after 15 minutes of inactivity and take about a minute to wake. Its free PostgreSQL database expires after 30 days, has no backups, and is deleted after the expiration grace period. Avoid entering real user or payment data. Remove the Render services after the presentation if you no longer need the preview.

Use `bash build.sh` as the build command and `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT` as the start command. The build applies migrations, adds any missing catalog games with `seed_steam_games`, and collects static files. Create the initial admin account through the host's one-off command console after deployment.

The local SQLite database, uploaded media, logs, and local secrets are excluded from Git. The live catalog is recreated from the seed command; existing local user accounts, wishlists, purchases, and library records are not copied. Game artwork can fall back to Steam's remote header images. Uploaded media needs persistent or object storage before relying on admin uploads in production.
