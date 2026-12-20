from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Shared Flask extensions. Initialized by create_app() in app.py.
db = SQLAlchemy()
login_manager = LoginManager()
