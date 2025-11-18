from datetime import datetime

class Kategori:
    def __init__(self, nama_kategori=None, kode_prefix=None, deskripsi=None):
        self.nama_kategori = nama_kategori
        self.kode_prefix = kode_prefix
        self.deskripsi = deskripsi
    
    def register(self, db):
        query = """
            INSERT INTO users (username, password, fullname, email, created_at)
            VALUES (%s, %s, %s, %s, %s)
        """
        
        db.run(
            query,
            (self.username, self.password, self.fullname, self.email, self.created_at),
            commit=True
        )
