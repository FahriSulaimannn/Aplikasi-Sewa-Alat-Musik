from conn import get_db_connection
from datetime import date, datetime

def cari_transaksi_aktif(keyword=""):
    conn = get_db_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        t.id_transaksi,
        p.nama,
        p.no_telepon,
        t.tanggal_mulai,
        t.tanggal_pengembalian
    FROM Transaksi t
    JOIN Pelanggan p ON t.id_pelangganFK = p.id_pelanggan
    WHERE t.total_biaya = 0
    AND (
        p.nama LIKE %s
        OR p.no_telepon LIKE %s
    )
    ORDER BY t.tanggal_mulai ASC
    """

    cari = f"%{keyword}%"
    cursor.execute(query, (cari, cari))

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data

def get_detail_transaksi_lengkap(id_transaksi):
    conn = get_db_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            t.id_transaksi,
            t.tanggal_mulai,
            t.tanggal_pengembalian,
            t.denda,
            t.total_biaya,
            p.nama AS nama_pelanggan,
            p.no_telepon,
            p.alamat
        FROM Transaksi t
        JOIN Pelanggan p
            ON t.id_pelangganFK = p.id_pelanggan
        WHERE t.id_transaksi = %s
    """, (id_transaksi,))

    header = cursor.fetchone()

    cursor.execute("""
        SELECT
            dt.id_alatFK,
            a.nama_alat,
            a.jenis,
            dt.harga_sewa,
            dt.jumlah_hari,
            dt.subtotal
        FROM Detail_Transaksi dt
        JOIN Alat_Musik a
            ON dt.id_alatFK = a.id_alat
        WHERE dt.id_transaksiFK = %s
    """, (id_transaksi,))

    alat_list = cursor.fetchall()

    total_subtotal = sum(item['subtotal'] for item in alat_list)

    cursor.close()
    conn.close()

    return {
        **header,
        "alat_list": alat_list,
        "total_subtotal": total_subtotal
    }


def hitung_denda(tanggal_pengembalian):
    hari_telat = (datetime.now() - tanggal_pengembalian).days

    if hari_telat > 0:
        return hari_telat * 10000

    return 0
    
def selesaikan_pengembalian(id_transaksi, denda, total_biaya, ids_alat):
    conn = get_db_connection()
    if conn is None:
        return None, "Koneksi database gagal."

    try:
        cursor = conn.cursor()

        cursor.execute("START TRANSACTION")

        # 1. Update denda dan total biaya transaksi
        tanggal_kembali = datetime.now().date()
        cursor.execute("""
            UPDATE Transaksi
            SET tanggal_pengembalian = %s, denda = %s, total_biaya = %s
            WHERE id_transaksi = %s
        """, (tanggal_kembali, denda, total_biaya, id_transaksi))

        # 2. Update status semua alat kembali tersedia
        cursor.execute(f"""
            UPDATE alat_musik SET status = %s
            WHERE id_alat IN ({','.join(['%s'] * len(ids_alat))})
        """, [True] + ids_alat)

        conn.commit()
        cursor.close()
        conn.close()
        return True, None

    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return None, str(e)

