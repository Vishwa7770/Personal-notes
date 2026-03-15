from flask_login import UserMixin
from flask_bcrypt import generate_password_hash, check_password_hash

# In-memory "database"
users = {}
notes = {}

class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password_hash = generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)