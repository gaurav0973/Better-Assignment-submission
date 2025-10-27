"""
Initialize the database - creates all tables
Run this once before starting the application
"""
from templates import app, init_db

# Load configuration
app.config.from_object('configurations.DevelopmentConfig')

# Initialize database connection
init_db()

with app.app_context():
    from templates.apps.models import db
    db.create_all()
    print("Database initialized successfully!")
    print("Created tables: tasks, comments")

