class LogBarang:
    def __init__(self, id=None, barang_id=None, aksi=None, kondisi=None, keterangan=None, tanggal=None):
        self.id = id
        self.barang_id = barang_id
        self.aksi = aksi
        self.kondisi = kondisi
        self.keterangan = keterangan
        self.tanggal = tanggal

    def get_all(db):
        query = """
            SELECT 
                log_barang.id,
                log_barang.tanggal,
                log_barang.aksi,
                log_barang.kondisi,
                log_barang.keterangan,
                barang.id AS barang_id,
                barang.kode_barang,
                barang.nama_barang
            FROM log_barang
            JOIN barang ON barang.id = log_barang.barang_id
            ORDER BY log_barang.tanggal DESC
        """
        return db.run(query)
    
    def create(self, db):
        query = """
            INSERT INTO log_barang (barang_id, aksi, kondisi, keterangan)
            VALUES (%s, %s, %s, %s)
        """
        params = (self.barang_id, self.aksi, self.kondisi, self.keterangan)
        return db.run(query, params, commit=True)