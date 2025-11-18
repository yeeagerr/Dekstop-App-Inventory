from datetime import datetime

class LogBarang:
    def __init__(self, id=None, barang_id=None, aksi=None, tanggal=None, kondisi=None, keterangan=None):
        self.id = id
        self.barang_id = barang_id
        self.aksi = aksi
        self.tanggal = tanggal or datetime.now()
        self.kondisi = kondisi
        self.keterangan = keterangan