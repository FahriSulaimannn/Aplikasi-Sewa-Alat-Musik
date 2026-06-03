from conn import get_db_connection


def transaksi_belum_dibayar():
    conn = get_db_connection()
    if conn is None:
        return None
    cursor = conn.cursor()
    sql = """
        SELECT
            t.id_transaksi,
            p.nama AS nama_pelanggan,
            t.tanggal_mulai,
            t.tanggal_pengembalian,
            GROUP_CONCAT(am.nama_alat SEPARATOR ', ') AS alat_disewa,
            SUM(dt.subtotal) AS subtotal
        FROM transaksi t
        JOIN pelanggan p ON t.id_pelangganFK = p.id_pelanggan
        JOIN detail_transaksi dt ON t.id_transaksi = dt.id_transaksiFK
        JOIN alat_musik am ON dt.id_alatFK = am.id_alat
        WHERE t.total_biaya = 0
        GROUP BY t.id_transaksi, p.nama, t.tanggal_mulai, t.tanggal_pengembalian
        ORDER BY t.tanggal_mulai ASC
    """
    cursor.execute(sql)
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def transaksi_sudah_dibayar():
    conn = get_db_connection()
    if conn is None:
        return None
    cursor = conn.cursor()
    sql = """
        SELECT
            t.id_transaksi,
            p.nama AS nama_pelanggan,
            t.tanggal_mulai,
            t.tanggal_pengembalian,
            GROUP_CONCAT(am.nama_alat SEPARATOR ', ') AS alat_disewa,
            SUM(dt.subtotal) AS subtotal
        FROM transaksi t
        JOIN pelanggan p ON t.id_pelangganFK = p.id_pelanggan
        JOIN detail_transaksi dt ON t.id_transaksi = dt.id_transaksiFK
        JOIN alat_musik am ON dt.id_alatFK = am.id_alat
        WHERE t.total_biaya > 0
        GROUP BY t.id_transaksi, p.nama, t.tanggal_mulai, t.tanggal_pengembalian
        ORDER BY t.tanggal_mulai ASC
    """
    cursor.execute(sql)
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


def total_pendapatan_harian():
    conn = get_db_connection()
    if conn is None:
        return None
    cursor = conn.cursor()
    sql = """
        SELECT
            CURDATE() AS tanggal,
            COUNT(t.id_transaksi) AS jumlah_transaksi,
            SUM(t.total_biaya) AS total_pendapatan
        FROM transaksi t
        WHERE t.total_biaya > 0
            AND DATE(t.tanggal_pengembalian) = CURDATE()
    """
    cursor.execute(sql)
    hasil = cursor.fetchone()
    cursor.close()
    conn.close()
    return hasil


def alat_paling_sering_disewa():
    conn = get_db_connection()
    if conn is None:
        return None
    cursor = conn.cursor()
    sql = """
        SELECT
            am.nama_alat,
            am.jenis,
            COUNT(dt.id_alatFK) AS total_disewa,
            SUM(dt.subtotal) AS total_pendapatan
        FROM detail_transaksi dt
        JOIN alat_musik am ON dt.id_alatFK = am.id_alat
        GROUP BY am.id_alat, am.nama_alat, am.jenis
        ORDER BY total_disewa DESC
    """
    cursor.execute(sql)
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil