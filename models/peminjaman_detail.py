from datetime import datetime
from models.log_barang import LogBarang

class PeminjamanDetail:
    def __init__(self, id=None, peminjaman_id=None, barang_id=None, status_pengembalian=None,
                 kondisi_saat_pinjam=None, kondisi_saat_kembali=None, tanggal_kembali=None):
        self.id = id
        self.peminjaman_id = peminjaman_id
        self.barang_id = barang_id
        self.status_pengembalian = status_pengembalian or 'DIPINJAM'
        self.kondisi_saat_pinjam = kondisi_saat_pinjam
        self.kondisi_saat_kembali = kondisi_saat_kembali
        self.tanggal_kembali = tanggal_kembali

    def validate(self):
        errors = []
        
        if not self.peminjaman_id:
            errors.append("ID Peminjaman wajib diisi!")
        
        if not self.barang_id:
            errors.append("Barang wajib dipilih!")
        
        valid_status = ['DIPINJAM', 'KEMBALI', 'RUSAK', 'HILANG']
        if self.status_pengembalian and self.status_pengembalian not in valid_status:
            errors.append(f"Status pengembalian tidak valid! Pilih: {', '.join(valid_status)}")
        
        return errors

    def validate_barang_tersedia(self, db):
        query = "SELECT id, nama_barang, status FROM barang WHERE id = %s"
        barang = db.fetch_one(query, (self.barang_id,))
        
        if not barang:
            return False, "Barang tidak ditemukan!"
        
        if barang['status'] != 'TERSEDIA':
            return False, f"Barang '{barang['nama_barang']}' tidak tersedia (Status: {barang['status']})"
        
        return True, barang

    def create(self, db):
        errors = self.validate()
        if errors:
            return False, "\n".join(errors)
        
        ok, result = self.validate_barang_tersedia(db)
        if not ok:
            return False, result
        
        try:
            # Cek apakah barang sudah ada dalam peminjaman yang sama
            query_check = """SELECT id FROM peminjaman_detail 
                            WHERE peminjaman_id = %s AND barang_id = %s"""
            existing = db.fetch_one(query_check, (self.peminjaman_id, self.barang_id))
            if existing:
                return False, "Barang sudah ada dalam peminjaman ini!"
            
            # Insert detail peminjaman
            query = """INSERT INTO peminjaman_detail 
                       (peminjaman_id, barang_id, status_pengembalian, kondisi_saat_pinjam) 
                       VALUES (%s, %s, %s, %s)"""
            params = (
                self.peminjaman_id, 
                self.barang_id, 
                self.status_pengembalian, 
                self.kondisi_saat_pinjam
            )
            cursor = db.run(query, params, commit=True)
            self.id = cursor.lastrowid
            
            # Update barang menjadi DIPINJAM
            query_update = "UPDATE barang SET status = 'DIPINJAM' WHERE id = %s"
            db.run(query_update, (self.barang_id,), commit=True)

            # 📌 **AUTO LOG – PINJAM**
            log = LogBarang(
                barang_id=self.barang_id,
                aksi="PINJAM",
                kondisi=self.kondisi_saat_pinjam,
                keterangan=f"Barang dipinjam melalui peminjaman ID {self.peminjaman_id}"
            )
            log.create(db)

            return True, "Barang berhasil ditambahkan ke peminjaman!"
        except Exception as e:
            return False, f"Gagal menambah detail: {str(e)}"

    def update(self, db):
        if not self.id:
            return False, "ID detail tidak valid!"
        
        try:
            # Ambil data lama
            query_get = """SELECT pd.*, b.id as barang_id 
                          FROM peminjaman_detail pd 
                          JOIN barang b ON pd.barang_id = b.id 
                          WHERE pd.id = %s"""
            existing = db.fetch_one(query_get, (self.id,))
            
            if not existing:
                return False, "Detail peminjaman tidak ditemukan!"
            
            # Update data detail
            query = """UPDATE peminjaman_detail SET 
                       status_pengembalian=%s, kondisi_saat_kembali=%s, tanggal_kembali=%s 
                       WHERE id=%s"""
            params = (
                self.status_pengembalian, 
                self.kondisi_saat_kembali, 
                self.tanggal_kembali or datetime.now().date(), 
                self.id
            )
            db.run(query, params, commit=True)
            
            # Tentukan status barang
            if self.status_pengembalian == 'KEMBALI':
                new_status = 'TERSEDIA'
            elif self.status_pengembalian == 'RUSAK':
                new_status = 'RUSAK'
            elif self.status_pengembalian == 'HILANG':
                new_status = 'HILANG'
            else:
                new_status = 'DIPINJAM'
            
            # Update status barang
            query_update_barang = "UPDATE barang SET status = %s WHERE id = %s"
            db.run(query_update_barang, (new_status, existing['barang_id']), commit=True)

            # 📌 **AUTO LOG**
            aksi_map = {
                'KEMBALI': 'KEMBALI',
                'RUSAK': 'RUSAK',
                'HILANG': 'HILANG'
            }

            log = LogBarang(
                barang_id=existing['barang_id'],
                aksi=aksi_map.get(self.status_pengembalian, 'UBAH'),
                kondisi=self.kondisi_saat_kembali,
                keterangan=f"Status barang berubah menjadi {self.status_pengembalian}"
            )
            log.create(db)

            return True, "Detail peminjaman berhasil diperbarui!"
        
        except Exception as e:
            return False, f"Gagal memperbarui detail: {str(e)}"

    def delete(self, db):
        """Hapus detail peminjaman"""
        if not self.id:
            return False, "ID detail tidak valid!"
        
        try:
            # Ambil barang_id dulu
            query_get = "SELECT barang_id, status_pengembalian FROM peminjaman_detail WHERE id = %s"
            detail = db.fetch_one(query_get, (self.id,))
            
            if not detail:
                return False, "Detail tidak ditemukan!"
            
            # Hapus detail
            query = "DELETE FROM peminjaman_detail WHERE id = %s"
            db.run(query, (self.id,), commit=True)
            
            # Kembalikan status barang jika masih dipinjam
            if detail['status_pengembalian'] == 'DIPINJAM':
                query_update = "UPDATE barang SET status = 'TERSEDIA' WHERE id = %s"
                db.run(query_update, (detail['barang_id'],), commit=True)
            
            return True, "Detail berhasil dihapus!"
        except Exception as e:
            return False, f"Gagal menghapus detail: {str(e)}"

    def get_by_peminjaman(db, peminjaman_id):
        """Ambil semua detail berdasarkan peminjaman_id"""
        query = """SELECT pd.*, b.nama_barang, b.kode_barang, k.kode_prefix,
                   CONCAT(k.kode_prefix, '-', b.kode_barang) as kode_full
                   FROM peminjaman_detail pd 
                   JOIN barang b ON pd.barang_id = b.id 
                   JOIN kategori k ON b.kategori_id = k.id
                   WHERE pd.peminjaman_id = %s
                   ORDER BY pd.id ASC"""
        return db.fetch_all(query, (peminjaman_id,))

    def get_barang_tersedia(db):
        """Ambil barang yang tersedia untuk dipinjam"""
        query = """SELECT b.*, k.nama_kategori, k.kode_prefix,
                   CONCAT(k.kode_prefix, '-', b.kode_barang) as kode_full
                   FROM barang b 
                   JOIN kategori k ON b.kategori_id = k.id
                   WHERE b.status = 'TERSEDIA'
                   ORDER BY b.nama_barang ASC"""
        return db.fetch_all(query)

    def delete_by_peminjaman(db, peminjaman_id):
        """Hapus semua detail berdasarkan peminjaman_id"""
        try:
            # Ambil semua barang_id
            query_get = """SELECT barang_id FROM peminjaman_detail 
                          WHERE peminjaman_id = %s AND status_pengembalian = 'DIPINJAM'"""
            details = db.fetch_all(query_get, (peminjaman_id,))
            
            # Update status barang menjadi TERSEDIA
            for detail in details:
                query_update = "UPDATE barang SET status = 'TERSEDIA' WHERE id = %s"
                db.run(query_update, (detail['barang_id'],), commit=True)
            
            # Hapus semua detail
            query = "DELETE FROM peminjaman_detail WHERE peminjaman_id = %s"
            db.run(query, (peminjaman_id,), commit=True)
            
            return True, "Semua detail berhasil dihapus!"
        except Exception as e:
            return False, f"Gagal menghapus detail: {str(e)}"