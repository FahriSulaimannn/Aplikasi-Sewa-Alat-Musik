from conn import get_db_connection

def tampilkan_pelanggan():
    """Ambil semua pelanggan. Return list of tuple, atau None jika gagal."""
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pelanggan")
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def cari_pelanggan(keyword):
    """Cari pelanggan by ID/nama/email (LIKE). Return list of tuple, atau None jika gagal."""
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    like_keyword = f"%{keyword}%"
    sql = """
        SELECT * FROM pelanggan
        WHERE id_pelanggan LIKE %s OR nama LIKE %s OR email LIKE %s
    """
    cursor.execute(sql, (like_keyword, like_keyword, like_keyword))
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def get_pelanggan_exact(keyword):
    """Cari exact match by ID/nama/email. Return list of tuple, atau None jika gagal."""
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    sql = """
        SELECT id_pelanggan, nama, alamat, no_telepon, email
        FROM pelanggan
        WHERE id_pelanggan = %s OR nama = %s OR email = %s
    """
    cursor.execute(sql, (keyword, keyword, keyword))
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def hapus_pelanggan(keyword):
    """Hapus pelanggan by ID/nama/email. Return jumlah baris terhapus, atau None jika gagal."""
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    sql = """
        DELETE FROM pelanggan
        WHERE id_pelanggan = %s OR nama = %s OR email = %s
    """
    cursor.execute(sql, (keyword, keyword, keyword))
    conn.commit()
    jumlah = cursor.rowcount
    cursor.close()
    conn.close()
    return jumlah