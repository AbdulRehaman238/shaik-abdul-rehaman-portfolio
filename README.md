# Django Portfolio — Admin-managed

A responsive personal portfolio built with Django, SQLite, Bootstrap 5, HTML and CSS. All portfolio content is managed from Django Admin; no editing of templates is needed for regular updates.

## 1. Requirements
- Python 3.10+ (Python 3.12 recommended)
- Internet connection for Bootstrap and Google Fonts CDN (the site still works with system fonts if Google Fonts is unavailable)

## 2. Run locally (Windows)
Open Command Prompt or PowerShell in this folder:

```powershell
py -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the portfolio and http://127.0.0.1:8000/admin/ for the admin panel. Sign in with the superuser you created.

## 3. Run locally (macOS / Linux)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 4. Add your content in Admin
1. Open `/admin/` and sign in.
2. Open **Portfolio profile** and add your name, role, tagline, biography, email, location, social links, profile picture and résumé. Only one profile record is allowed.
3. Add **Projects** with a clear title, summary, category, year, project image and optional external link.
4. Add **Skills**, **Experience**, **Education** and **Testimonials** as needed.
5. Contact form submissions are saved under **Contact messages**.
6. Use `sort_order` to control display order (smaller numbers appear first). Project images and profile photos are uploaded through the admin form.

## 5. Important before public deployment
- Set a long, unique `DJANGO_SECRET_KEY` environment variable.
- Set `DJANGO_DEBUG=False`.
- Set `DJANGO_ALLOWED_HOSTS` to your exact host name (comma-separated).
- Run `python manage.py check --deploy`.
- Back up `db.sqlite3` and the `media/` directory together. They contain your portfolio content and uploaded images.
- Use HTTPS. Never share your `/admin/` password.
- This starter intentionally uses SQLite only. Do not deploy multiple app instances against one SQLite file.

## 6. Free hosting: PythonAnywhere (SQLite-friendly option)
Free-plan limits and policies can change; verify current details on the provider's pricing/help pages before deploying. This project uses SQLite and local uploaded media, so choose a host where the SQLite database and media directory persist between restarts. A typical ephemeral container host can erase local files on redeploy/restart; do not assume SQLite persists there.

High-level PythonAnywhere deployment:
1. Create a free account and open a **Bash console**.
2. Clone your GitHub repository (or upload this project) into `/home/YOUR_USERNAME/django_portfolio`.
3. Create a virtual environment and install dependencies:
   ```bash
   cd ~/django_portfolio
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. Run migrations and create an admin user:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```
5. In the PythonAnywhere **Web** tab, create a new web app and choose the manual configuration / Python version compatible with this project.
6. Edit the WSGI configuration file and replace its contents with:
   ```python
   import os
   import sys
   project_home = '/home/YOUR_USERNAME/django_portfolio'
   if project_home not in sys.path:
       sys.path.insert(0, project_home)
   os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio.settings'
   os.environ['DJANGO_SECRET_KEY'] = 'PASTE_A_LONG_RANDOM_SECRET'
   os.environ['DJANGO_DEBUG'] = 'False'
   os.environ['DJANGO_ALLOWED_HOSTS'] = 'YOUR_USERNAME.pythonanywhere.com'
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
7. In the Web tab, set the virtualenv path to `/home/YOUR_USERNAME/django_portfolio/.venv`.
8. Add a static files mapping: URL `/static/` → directory `/home/YOUR_USERNAME/django_portfolio/staticfiles`.
9. Add a media mapping: URL `/media/` → directory `/home/YOUR_USERNAME/django_portfolio/media`.
10. Click **Reload**. Visit `https://YOUR_USERNAME.pythonanywhere.com/` and `/admin/`.

If the free plan does not permit the chosen Python version, app configuration, or usage you need, follow the provider's current documentation; do not assume a feature is included. Some free plans sleep or impose resource / outbound-network restrictions.

## 7. Updating after deployment
- For content changes, use the online `/admin/` panel. No code deployment is required.
- For code changes, push to GitHub, pull the changes in the Bash console, activate `.venv`, run `python manage.py migrate` if models changed, run `python manage.py collectstatic --noinput`, then reload the web app.
- Keep a separate backup of `db.sqlite3` and `media/`. A code repository should not be the only backup.

## 8. Project structure
- `portfolio/` — Django project configuration
- `core/` — models, admin registration and views
- `templates/core/` — portfolio page
- `static/core/` — CSS and JavaScript
- `media/` — uploaded profile/project images (created as needed)
- `db.sqlite3` — created by migrations

## 9. Notes
- The design is an original responsive editorial portfolio inspired by the clean typography, spacious layout and project-led presentation common in designer portfolio templates. It is not a pixel-perfect copy of the linked Figma file.
- Contact submissions are stored in the database; email notifications are not configured.
- Static CSS/JS are served by WhiteNoise locally and can also be mapped by the hosting provider.
