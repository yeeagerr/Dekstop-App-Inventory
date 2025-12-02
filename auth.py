class Auth:
    def __init__(self, email_login=None, password_login=None):
        self.email_login = email_login
        self.password_login = password_login
    
    def login_action(self, db):
        email = self.email_login.get()
        password = self.password_login.get()
        
        if not email or not password:
            self.status_label_login.configure(text="Email dan password harus diisi!")
            return
            
        query_find_user = "SELECT * FROM users where email = %s AND password = %s " 
        findUser = db.fetch_one(query_find_user, (email, password))

        return findUser
    
