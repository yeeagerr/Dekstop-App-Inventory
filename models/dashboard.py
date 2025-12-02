class Dashboard:
    def __init__(self, db_instance):
        self.db = db_instance

    def get_stats(self):
        try:
            user_data = self.db.fetch_one("SELECT COUNT(*) as total FROM users")
            barang_data = self.db.fetch_one("SELECT COUNT(*) as total FROM barang")
            pinjam_data = self.db.fetch_one("SELECT COUNT(*) as total FROM peminjaman WHERE status = 'DIPINJAM'")
            rusak_data = self.db.fetch_one("SELECT COUNT(*) as total FROM barang WHERE kondisi = 'RUSAK'")

            return {
                "users": user_data['total'] if user_data else 0,
                "products": barang_data['total'] if barang_data else 0,
                "active_loans": pinjam_data['total'] if pinjam_data else 0,
                "damaged_items": rusak_data['total'] if rusak_data else 0
            }
        except Exception as e:
            print(f"Error stats: {e}")
            return {"users": 0, "products": 0, "active_loans": 0, "damaged_items": 0}

    def get_recent_loans(self, limit=10):
        try:
            query = """
                SELECT id, nama_peminjam, tanggal_pinjam, status, keterangan 
                FROM peminjaman 
                ORDER BY created_at DESC 
                LIMIT %s
            """
            return self.db.fetch_all(query, (limit,))
        except Exception as e:
            print(f"Error fetching recent loans: {e}")
            return []