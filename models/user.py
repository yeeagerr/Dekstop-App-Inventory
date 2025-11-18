from datetime import datetime

class User:
    def __init__(self, id=None, username=None, password=None, fullname=None, email=None, created_at=None):
        self.id = id
        self.username = username
        self.password = password
        self.fullname = fullname
        self.email = email
        self.created_at = created_at or datetime.now()