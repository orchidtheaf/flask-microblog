from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)  #creates Flask application instance
app.config.from_object(Config)  #read and apply Config class
db = SQLAlchemy(app)
migrate = Migrate(app, db)

from app import routes, models