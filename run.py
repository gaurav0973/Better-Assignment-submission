from templates import app, init_db
#Load this config object for development mode
app.config.from_object('configurations.DevelopmentConfig')

# Initialize database after config is loaded
init_db()

app.run()