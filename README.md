# Flask Freelancing Agency Portfolio

## 1. Setup (Windows)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

If you previously downloaded an earlier version, extract this updated ZIP into a **new folder** or replace the old project files. The new `extensions.py` fixes the circular import between `app.py` and `models.py`.

## 2. Admin
Open http://127.0.0.1:5000/admin/login
Development defaults:
- Username: admin
- Password: ChangeMe123!

Change these before deployment using environment variables:
- `SECRET_KEY`
- `ADMIN_USERNAME`
- `ADMIN_PASSWORD`
- `BRAND_NAME`
- `DATABASE_URL` (optional)

Example PowerShell:
```powershell
$env:SECRET_KEY="replace-with-a-long-random-secret"
$env:ADMIN_USERNAME="your-admin"
$env:ADMIN_PASSWORD="a-strong-unique-password"
$env:BRAND_NAME="Your confirmed agency name"
python app.py
```

## 3. Features
- Responsive dark agency website
- Home, Services, About, Portfolio, Contact pages
- SQLite database using Flask-SQLAlchemy
- Shared extensions in `extensions.py` to avoid circular imports
- Contact inquiry form and admin inbox
- Admin login and project create/read/update/delete

## 4. Before public launch
This is a starter MVP. Before production deployment:
- Set strong environment secrets and unique admin credentials.
- Disable Flask debug mode.
- Add CSRF protection (e.g. Flask-WTF), rate limiting and email verification/notification.
- Use HTTPS and a production WSGI server (e.g. Gunicorn on Linux).
- Configure backups and privacy/terms pages.
- Review and test all forms and access controls.
- Replace placeholder agency name, copy, and sample visuals with approved brand assets.
