from datetime import datetime

class PeminjamanDetail:
    def __init__(self, id=None, peminjaman_id=None, barang_id=None, status_pengembalian=None,
                 kondisi_saat_pinjam=None, kondisi_saat_kembali=None, tanggal_kembali=None):
        self.id = id
        self.peminjaman_id = peminjaman_id
        self.barang_id = barang_id
        self.status_pengembalian = status_pengembalian
        self.kondisi_saat_pinjam = kondisi_saat_pinjam
        self.kondisi_saat_kembali = kondisi_saat_kembali
        self.tanggal_kembali = tanggal_kembali