from datetime import datetime

class Kategori:
    def __init__(self, nama_kategori=None, kode_prefix=None, deskripsi=None):
        self.nama_kategori = nama_kategori
        self.kode_prefix = kode_prefix
        self.deskripsi = deskripsi
    
    def create(self, db):
        query = "INSERT INTO kategori (nama_kategori, kode_prefix, deskripsi) values (%s, %s, %s)"
        db.run(query, (self.nama_kategori, self.kode_prefix, self.deskripsi), commit=True)
