from datetime import datetime

class User:
    def __init__(self, username=None, password=None, fullname=None, email=None, created_at=None):
        self.username = username
        self.password = password
        self.fullname = fullname
        self.email = email
        self.created_at = created_at or datetime.now()
    
    def register(self, db):
        check_query = "SELECT * FROM users WHERE email = %s"
        existing_user = db.fetch_one(check_query, (self.email,))

        if existing_user:
            print("EMAIL SUDAH TERDAFTAR !!!")
            return False, "Email sudah terdaftar!"

        query = """
            INSERT INTO users (username, password, fullname, email, created_at)
            VALUES (%s, %s, %s, %s, %s)
        """

        db.run(query, 
               (self.username, self.password, self.fullname, self.email, self.created_at), 
               commit=True)

        print("Registrasi berhasil!")
        return True, "Registrasi berhasil!"
