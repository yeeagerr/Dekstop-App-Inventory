from datetime import datetime

class Peminjaman:
    def __init__(self, id=None, nama_peminjam=None, tanggal_pinjam=None, tanggal_kembali=None,
                 status=None, keterangan=None, created_at=None):
        self.id = id
        self.nama_peminjam = nama_peminjam
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status
        self.keterangan = keterangan
        self.created_at = created_at or datetime.now()