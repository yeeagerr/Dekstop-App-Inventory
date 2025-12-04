from datetime import datetime

class Kategori:
    def __init__(self, nama_kategori, kode_prefix, deskripsi="", id=None):
        self.id = id
        self.nama_kategori = nama_kategori
        self.kode_prefix = kode_prefix
        self.deskripsi = deskripsi

    @staticmethod
    def get_all(db):
        query = "SELECT * FROM kategori ORDER BY id DESC"
        return db.fetch_all(query)

    def create(self, db):
        query = "INSERT INTO kategori (nama_kategori, kode_prefix, deskripsi) VALUES (%s, %s, %s)"
        params = (self.nama_kategori, self.kode_prefix, self.deskripsi)
        db.run(query, params, commit=True)

    def update(self, db):
        if self.id is None:
            return False
        query = "UPDATE kategori SET nama_kategori=%s, kode_prefix=%s, deskripsi=%s WHERE id=%s"
        params = (self.nama_kategori, self.kode_prefix, self.deskripsi, self.id)
        db.run(query, params, commit=True)

    def delete(self, db):
        if self.id is None:
            return False
        query = "DELETE FROM kategori WHERE id=%s"
        db.run(query, (self.id,), commit=True)