from datetime import datetime

class Barang:
    def __init__(self, id=None, kategori_id=None, kode_barang=None, nama_barang=None,
                 deskripsi=None, kondisi=None, status=None, created_at=None):
        self.id = id
        self.kategori_id = kategori_id
        self.kode_barang = kode_barang
        self.nama_barang = nama_barang
        self.deskripsi = deskripsi
        self.kondisi = kondisi
        self.status = status
        self.created_at = created_at or datetime.now()

    def get_all(db):
        print("TRIGGERED = = = = = =")
        query = """
            SELECT 
                b.*, 
                k.nama_kategori,
                k.kode_prefix
            FROM barang b
            LEFT JOIN kategori k ON b.kategori_id = k.id
            ORDER BY b.id DESC
        """
        return db.fetch_all(query)

    def create(self, db):
        query = """
            INSERT INTO barang (kategori_id, kode_barang, nama_barang, deskripsi, kondisi, status, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        params = (self.kategori_id, self.kode_barang, self.nama_barang,
                  self.deskripsi, self.kondisi, self.status, self.created_at)
        db.run(query, params, commit=True)
        return True, "Barang berhasil ditambahkan!"

    def update(self, db):
        if self.id is None:
            return False, "ID barang tidak ditemukan!"

        query = """
            UPDATE barang 
            SET kategori_id=%s, kode_barang=%s, nama_barang=%s, deskripsi=%s, kondisi=%s, status=%s
            WHERE id=%s
        """
        params = (self.kategori_id, self.kode_barang, self.nama_barang, self.deskripsi,
                  self.kondisi, self.status, self.id)
        db.run(query, params, commit=True)
        return True, "Barang berhasil diperbarui!"

    def delete(self, db):
        if self.id is None:
            return False, "ID barang tidak ditemukan!"

        query = "DELETE FROM barang WHERE id=%s"
        db.run(query, (self.id,), commit=True)
        return True, "Barang berhasil dihapus!"
