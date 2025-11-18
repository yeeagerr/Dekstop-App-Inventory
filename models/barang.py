from datetime import datetime

class Barang:
    def __init__(self, id=None, kategori_id=None, kode_barang=None, nama_barang=None,
                 deskripsi=None, kondisi=None, status=None, created_at=None):
        self.kategori_id = kategori_id
        self.kode_barang = kode_barang
        self.nama_barang = nama_barang
        self.deskripsi = deskripsi
        self.kondisi = kondisi
        self.status = status
        self.created_at = created_at or datetime.now()