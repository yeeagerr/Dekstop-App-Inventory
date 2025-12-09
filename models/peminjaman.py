from datetime import datetime

class Peminjaman:
    # Status flow: DIPROSES → DIPINJAM → SELESAI/TERLAMBAT
    # DIBATALKAN bisa dari status manapun (kecuali sudah final)
    
    FINAL_STATUS = ['SELESAI', 'TERLAMBAT', 'DIBATALKAN']
    
    def __init__(self, id=None, nama_peminjam=None, tanggal_pinjam=None, tanggal_kembali=None,
                 status=None, keterangan=None, created_at=None):
        self.id = id
        self.nama_peminjam = nama_peminjam
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status or 'DIPROSES'
        self.keterangan = keterangan
        self.created_at = created_at or datetime.now()

    def validate(self):
        """Validasi data peminjaman"""
        errors = []
        
        if not self.nama_peminjam or self.nama_peminjam.strip() == "":
            errors.append("Nama peminjam wajib diisi!")
        elif len(self.nama_peminjam) < 3:
            errors.append("Nama peminjam minimal 3 karakter!")
        elif len(self.nama_peminjam) > 150:
            errors.append("Nama peminjam maksimal 150 karakter!")
        
        if not self.tanggal_pinjam:
            errors.append("Tanggal pinjam wajib diisi!")
        
        if self.tanggal_kembali and self.tanggal_pinjam:
            if isinstance(self.tanggal_pinjam, str):
                tgl_pinjam = datetime.strptime(self.tanggal_pinjam, "%Y-%m-%d")
            else:
                tgl_pinjam = self.tanggal_pinjam
                
            if isinstance(self.tanggal_kembali, str):
                tgl_kembali = datetime.strptime(self.tanggal_kembali, "%Y-%m-%d")
            else:
                tgl_kembali = self.tanggal_kembali
                
            if tgl_kembali < tgl_pinjam:
                errors.append("Tanggal kembali tidak boleh sebelum tanggal pinjam!")
        
        return errors

    def create(self, db):
        """Insert peminjaman baru - status otomatis DIPROSES"""
        errors = self.validate()
        if errors:
            return False, "\n".join(errors)
        
        try:
            # Status otomatis DIPROSES saat create
            query = """INSERT INTO peminjaman 
                       (nama_peminjam, tanggal_pinjam, tanggal_kembali, status, keterangan) 
                       VALUES (%s, %s, %s, 'DIPROSES', %s)"""
            params = (
                self.nama_peminjam.strip(), 
                self.tanggal_pinjam, 
                self.tanggal_kembali if self.tanggal_kembali else None, 
                self.keterangan
            )
            cursor = db.run(query, params, commit=True)
            self.id = cursor.lastrowid
            self.status = 'DIPROSES'
            return True, "Peminjaman berhasil ditambahkan!"
        except Exception as e:
            return False, f"Gagal menambah peminjaman: {str(e)}"

    def update(self, db):
        """Update peminjaman - tanpa mengubah status"""
        if not self.id:
            return False, "ID peminjaman tidak valid!"
        id_self = self.id
        # Cek apakah status sudah final
        current = self.get_by_id(db, id_self)
        if current and current['status'] in self.FINAL_STATUS:
            return False, f"Peminjaman dengan status '{current['status']}' tidak dapat diedit!"
        
        errors = self.validate()
        if errors:
            print("ERROR = = = =", errors)
            return False, "\n".join(errors)
        
        try:
            print("DEBUG = = = = ", current)
            # Update tanpa mengubah status
            query = """UPDATE peminjaman SET 
                       nama_peminjam=%s, tanggal_pinjam=%s, tanggal_kembali=%s, 
                       keterangan=%s 
                       WHERE id=%s"""
            params = (
                self.nama_peminjam.strip(), 
                self.tanggal_pinjam, 
                self.tanggal_kembali if self.tanggal_kembali else None, 
                self.keterangan, 
                self.id
            )
            db.run(query, params, commit=True)
            return True, "Peminjaman berhasil diperbarui!"
        except Exception as e:
            return False, f"Gagal memperbarui peminjaman: {str(e)}"

    def delete(self, db):
        """Hapus peminjaman beserta detailnya"""
        if not self.id:
            return False, "ID peminjaman tidak valid!"
        
        try:
            # Update status barang yang masih dipinjam menjadi TERSEDIA
            query_get_barang = """SELECT barang_id FROM peminjaman_detail 
                                 WHERE peminjaman_id = %s AND status_pengembalian = 'DIPINJAM'"""
            details = db.fetch_all(query_get_barang, (self.id,))
            
            for detail in details:
                query_update_barang = "UPDATE barang SET status = 'TERSEDIA' WHERE id = %s"
                db.run(query_update_barang, (detail['barang_id'],), commit=True)
            
            # Hapus detail peminjaman
            query_detail = "DELETE FROM peminjaman_detail WHERE peminjaman_id = %s"
            db.run(query_detail, (self.id,), commit=True)
            
            # Hapus peminjaman
            query = "DELETE FROM peminjaman WHERE id = %s"
            db.run(query, (self.id,), commit=True)
            
            return True, "Peminjaman berhasil dihapus!"
        except Exception as e:
            return False, f"Gagal menghapus peminjaman: {str(e)}"

    def proses_to_dipinjam(db, id):
        """Ubah status dari DIPROSES ke DIPINJAM"""
        current = Peminjaman.get_by_id(db, id)
        if not current:
            return False, "Peminjaman tidak ditemukan!"
        
        if current['status'] != 'DIPROSES':
            return False, "Hanya peminjaman dengan status DIPROSES yang bisa diubah ke DIPINJAM!"
        
        # Cek apakah ada barang yang dipinjam
        query_check = "SELECT COUNT(*) as count FROM peminjaman_detail WHERE peminjaman_id = %s"
        result = db.fetch_one(query_check, (id,))
        if not result or result['count'] == 0:
            return False, "Tidak ada barang yang dipinjam! Tambahkan barang terlebih dahulu."
        
        try:
            query = "UPDATE peminjaman SET status = 'DIPINJAM' WHERE id = %s"
            db.run(query, (id,), commit=True)
            return True, "Status berhasil diubah menjadi DIPINJAM!"
        except Exception as e:
            return False, f"Gagal mengubah status: {str(e)}"

    def dipinjam_to_selesai(db, id):
        """Ubah status dari DIPINJAM ke SELESAI"""
        current = Peminjaman.get_by_id(db, id)
        if not current:
            return False, "Peminjaman tidak ditemukan!"
        
        if current['status'] != 'DIPINJAM':
            return False, "Hanya peminjaman dengan status DIPINJAM yang bisa diselesaikan!"
        
        query_check = """SELECT COUNT(*) as count FROM peminjaman_detail 
                        WHERE peminjaman_id = %s AND status_pengembalian = 'DIPINJAM'"""
        result = db.fetch_one(query_check, (id,))
        if result and result['count'] > 0:
            return False, f"Masih ada {result['count']} barang yang belum dikembalikan!"
        
        try:
            query = "UPDATE peminjaman SET status = 'SELESAI' WHERE id = %s"
            db.run(query, (id,), commit=True)
            return True, "Peminjaman berhasil diselesaikan!"
        except Exception as e:
            return False, f"Gagal mengubah status: {str(e)}"

    def dipinjam_to_terlambat(db, id):
        """Ubah status dari DIPINJAM ke TERLAMBAT"""
        current = Peminjaman.get_by_id(db, id)
        if not current:
            return False, "Peminjaman tidak ditemukan!"
        
        if current['status'] != 'DIPINJAM':
            return False, "Hanya peminjaman dengan status DIPINJAM yang bisa ditandai terlambat!"
        
        try:
            query = "UPDATE peminjaman SET status = 'TERLAMBAT' WHERE id = %s"
            db.run(query, (id,), commit=True)
            return True, "Status berhasil diubah menjadi TERLAMBAT!"
        except Exception as e:
            return False, f"Gagal mengubah status: {str(e)}"

    def batalkan(db, id):
        """Batalkan peminjaman (bisa dari DIPROSES atau DIPINJAM)"""
        current = Peminjaman.get_by_id(db, id)
        if not current:
            return False, "Peminjaman tidak ditemukan!"
        
        if current['status'] in Peminjaman.FINAL_STATUS:
            return False, f"Peminjaman dengan status '{current['status']}' tidak dapat dibatalkan!"
        
        try:
            # Kembalikan status semua barang yang masih dipinjam
            query_get = """SELECT barang_id FROM peminjaman_detail 
                          WHERE peminjaman_id = %s AND status_pengembalian = 'DIPINJAM'"""
            details = db.fetch_all(query_get, (id,))
            
            for detail in details:
                query_update = "UPDATE barang SET status = 'TERSEDIA' WHERE id = %s"
                db.run(query_update, (detail['barang_id'],), commit=True)
            
            # Update status detail menjadi KEMBALI
            query_detail = """UPDATE peminjaman_detail SET status_pengembalian = 'KEMBALI', 
                             tanggal_kembali = CURDATE() 
                             WHERE peminjaman_id = %s AND status_pengembalian = 'DIPINJAM'"""
            db.run(query_detail, (id,), commit=True)
            
            # Update status peminjaman
            query = "UPDATE peminjaman SET status = 'DIBATALKAN' WHERE id = %s"
            db.run(query, (id,), commit=True)
            
            return True, "Peminjaman berhasil dibatalkan!"
        except Exception as e:
            return False, f"Gagal membatalkan: {str(e)}"

    def get_all(db):
        """Ambil semua data peminjaman"""
        query = """SELECT p.*, 
                   (SELECT COUNT(*) FROM peminjaman_detail pd WHERE pd.peminjaman_id = p.id) as jumlah_barang,
                   (SELECT COUNT(*) FROM peminjaman_detail pd WHERE pd.peminjaman_id = p.id AND pd.status_pengembalian = 'DIPINJAM') as belum_kembali
                   FROM peminjaman p 
                   ORDER BY p.id DESC"""
        return db.fetch_all(query)
    
    @staticmethod
    def get_by_id(db, id):
        """Ambil peminjaman berdasarkan ID"""
        query = "SELECT * FROM peminjaman WHERE id = %s"
        return db.fetch_one(query, (id,))

    def is_editable(status):
        """Cek apakah peminjaman masih bisa diedit"""
        return status not in Peminjaman.FINAL_STATUS

    def get_next_action(status):
        """Dapatkan aksi selanjutnya berdasarkan status"""
        if status == 'DIPROSES':
            return [('DIPINJAM', 'Proses Pinjam', '#3498DB')]
        elif status == 'DIPINJAM':
            return [
                ('SELESAI', 'Selesai', '#27AE60'),
                ('TERLAMBAT', 'Terlambat', '#E74C3C')
            ]
        return []