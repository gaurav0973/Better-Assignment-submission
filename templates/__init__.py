from flask import Flask

app = Flask(__name__,
 	static_folder = './public',
 	template_folder="./static")

# Import models but don't initialize db yet
from templates.apps.models import db

def init_db():
    """Initialize database - call this after loading config"""
    db.init_app(app)
    return db

from templates.apps.views import app_blueprint, api_blueprint
# register the blueprints
app.register_blueprint(app_blueprint)
app.register_blueprint(api_blueprint)
