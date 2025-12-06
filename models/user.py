from datetime import datetime

class User:
    def __init__(self, username=None, password=None, fullname=None, email=None, created_at=None, id=None):
        self.id = id
        self.username = username
        self.password = password
        self.fullname = fullname
        self.email = email
        self.created_at = created_at or datetime.now()

    def get_all(db):
        query = "SELECT * FROM users ORDER BY id DESC"
        return db.fetch_all(query)

    def create(self, db):
        check_query = "SELECT id FROM users WHERE email = %s"
        existing_user = db.fetch_one(check_query, (self.email,))

        if existing_user:
            return False, "Email sudah terdaftar!"

        query = """
            INSERT INTO users (username, password, fullname, email, created_at)
            VALUES (%s, %s, %s, %s, %s)
        """
        params = (self.username, self.password, self.fullname, self.email, self.created_at)
        db.run(query, params, commit=True)
        return True, "Registrasi berhasil!"

    def update(self, db):
        if self.id is None:
            return False, "ID user tidak ditemukan!"

        check_query = "SELECT id FROM users WHERE email = %s AND id != %s"
        existing_user = db.fetch_one(check_query, (self.email, self.id))

        if existing_user:
            return False, "Email sudah dipakai user lain!"

        query = """
            UPDATE users 
            SET username=%s, password=%s, fullname=%s, email=%s 
            WHERE id=%s
        """
        params = (self.username, self.password, self.fullname, self.email, self.id)
        db.run(query, params, commit=True)
        return True, "Data user berhasil diperbarui!"

    def delete(self, db):
        if self.id is None:
            return False, "ID user tidak ditemukan!"

        query = "DELETE FROM users WHERE id=%s"
        db.run(query, (self.id,), commit=True)
        return True, "User berhasil dihapus!"
