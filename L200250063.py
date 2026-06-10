from conn import get_db_connection

def simpan_transaksi(id_pelanggan, tgl_sewa, tgl_kembali, detail_list):
    conn = get_db_connection()
    if conn is None:
        return None, "Koneksi database gagal."

    try:
        cursor = conn.cursor()

        cursor.execute("START TRANSACTION")

        cursor.execute("""
            INSERT INTO transaksi (id_pelangganFK, tanggal_mulai, tanggal_pengembalian, denda, total_biaya)
            VALUES (%s, %s, %s, 0, 0)
        """, (id_pelanggan, tgl_sewa, tgl_kembali))
        id_transaksi = cursor.lastrowid

        for item in detail_list:
            cursor.execute("""
                INSERT INTO detail_transaksi
                    (id_transaksiFk, id_alatFK, harga_sewa, jumlah_hari, subtotal)
                VALUES (%s, %s, %s, %s, %s)
            """, (id_transaksi, item['id_alat'], item['harga'], item['durasi'], item['subtotal']))

            cursor.execute("""
                UPDATE alat_musik SET status = %s WHERE id_alat = %s
            """, (False, item['id_alat']))

        conn.commit()
        cursor.close()
        conn.close()
        return id_transaksi, None

    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return None, str(e)

def get_id_alat_by_transaksi(id_transaksi):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    sql = """
        SELECT id_alatFK
        FROM detail_transaksi
        WHERE id_transaksiFk = %s
    """
    cursor.execute(sql, (id_transaksi,))
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def batalkan_transaksi(id_transaksi):
    conn = get_db_connection()
    if conn is None:
        return None, "Koneksi database gagal."

    try:
        cursor = conn.cursor()

        cursor.execute("START TRANSACTION")

        cursor.execute("""
            SELECT id_alatFK FROM detail_transaksi
            WHERE id_transaksiFk = %s
        """, (id_transaksi,))
        id_alat_list = cursor.fetchall()

        if not id_alat_list:
            conn.rollback()
            cursor.close()
            conn.close()
            return 0, None

        for (id_alat,) in id_alat_list:
            cursor.execute("""
                UPDATE alat_musik SET status = %s WHERE id_alat = %s
            """, (True, id_alat))

        cursor.execute("""
            DELETE FROM detail_transaksi WHERE id_transaksiFk = %s
        """, (id_transaksi,))

        cursor.execute("""
            DELETE FROM transaksi WHERE id_transaksi = %s
        """, (id_transaksi,))

        conn.commit()
        cursor.close()
        conn.close()
        return 1, None

    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return None, str(e)