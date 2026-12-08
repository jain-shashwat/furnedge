# Deploying FurnEdge on PythonAnywhere (free plan)

The site will be live at `https://<username>.pythonanywhere.com`. Replace `<username>` with your PythonAnywhere username everywhere below.

## 1. Create the account
Sign up for a free "Beginner" account at https://www.pythonanywhere.com.

## 2. Get the code and install packages
Open **Consoles → Bash** and run:

```bash
git clone https://github.com/jain-shashwat/furnedge.git
cd furnedge
mkvirtualenv --python=python3.13 furnedge
pip install -r requirements.txt
```

## 3. Create the database and static files
Still in the same console, run:

```bash
export DJANGO_DEBUG=0 DJANGO_ALLOWED_HOSTS=<username>.pythonanywhere.com
python manage.py migrate
python manage.py seed_demo          # optional: loads the demo catalog/projects
python manage.py createsuperuser    # your admin login
python manage.py collectstatic --noinput
```

To use the data from your PC instead of the demo data, upload your local `db.sqlite3` into `/home/<username>/furnedge/` from the **Files** tab. Do this in place of `seed_demo` and `createsuperuser`.

## 4. Create the web app
On the **Web** tab, click **Add a new web app**, choose **Manual configuration** (not "Django"), then pick **Python 3.13**.

Then fill in:

- **Source code**: `/home/<username>/furnedge`
- **Virtualenv**: `/home/<username>/.virtualenvs/furnedge`
- **Static files**: add two mappings:

  | URL | Directory |
  |---|---|
  | `/static/` | `/home/<username>/furnedge/staticfiles` |
  | `/media/` | `/home/<username>/furnedge/media` |

- **Security**: turn on **Force HTTPS**.

## 5. Edit the WSGI file
On the Web tab, open the **WSGI configuration file** link. Delete everything in it and paste:

```python
import os, sys

path = '/home/<username>/furnedge'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'furnedge_site.settings'
os.environ['DJANGO_DEBUG'] = '0'
os.environ['DJANGO_ALLOWED_HOSTS'] = '<username>.pythonanywhere.com'
os.environ['DJANGO_SECRET_KEY'] = '<paste a long random string here>'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

To generate a secret key, run this in the Bash console:
`python -c "import secrets; print(secrets.token_urlsafe(50))"`

## 6. Reload
Click the green **Reload** button on the Web tab, then open your site. The admin is at `/admin/`.

## Updating the site later
Push from your PC as usual. Then, in a PythonAnywhere Bash console, run:

```bash
cd ~/furnedge && workon furnedge
git pull
python manage.py migrate
python manage.py collectstatic --noinput
```

Then click **Reload** on the Web tab.

## Free-plan notes
- Click **"Run until 3 months from today"** on the Web tab at least once every 3 months, or the site is paused.
- Custom domains (e.g. furnedge.in) need a paid plan. On the free plan you get `<username>.pythonanywhere.com`.
- The free plan can only send outgoing web requests to approved sites. Enquiries are saved to the database and show up in the admin.
