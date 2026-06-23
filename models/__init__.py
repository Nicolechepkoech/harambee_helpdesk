from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager


db = SQLAlchemy()

login_manager = LoginManager()

login_manager.login_view = "login"


# Import models after db is created
from .user import User
from .ticket import Ticket
from .technician import Technician
from .inventory import EquipmentInventory