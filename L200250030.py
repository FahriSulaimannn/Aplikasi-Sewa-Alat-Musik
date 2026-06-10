from conn import get_db_connection

def tampilkan_pelanggan():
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
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    like_keyword = f"%{keyword}%"
    sql = """
        SELECT * FROM pelanggan
        WHERE id_pelanggan LIKE %s OR nama LIKE %s
    """
    cursor.execute(sql, (like_keyword, like_keyword))
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def tambah_pelanggan(nama, alamat, no_telepon, email):
    conn = get_db_connection()
    if conn is None:
        return None
    cursor = conn.cursor()

    sql = """
    INSERT INTO pelanggan (nama, alamat, no_telepon, email)
    VALUES (%s, %s, %s, %s)
    """
    data = (nama, alamat, no_telepon, email)
    cursor.execute(sql, data)
    conn.commit()
    cursor.close()
    conn.close()
    return cursor.lastrowid

def edit_pelanggan(id_pelanggan, nama=None, alamat=None, no_telepon=None, email=None):
    update_fields = []
    params = []

    if nama:
        update_fields.append("nama = %s")
        params.append(nama)
    if alamat:
        update_fields.append("alamat = %s")
        params.append(alamat)
    if no_telepon:
        update_fields.append("no_telepon = %s")
        params.append(no_telepon)
    if email:
        update_fields.append("email = %s")
        params.append(email)

    if not update_fields:
        raise ValueError("Minimal satu field harus diisi untuk diupdate.")

    params.append(id_pelanggan)

    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    sql = f"UPDATE pelanggan SET {', '.join(update_fields)} WHERE id_pelanggan = %s"

    try:
        cursor.execute(sql, tuple(params))
        conn.commit()
        return cursor.rowcount 
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()

def get_pelanggan_exact(keyword):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    sql = """
        SELECT id_pelanggan, nama, alamat, no_telepon, email
        FROM pelanggan
        WHERE id_pelanggan = %s
    """
    cursor.execute(sql, (keyword,))
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def hapus_pelanggan(keyword):
    conn = get_db_connection()
    if conn is None:
        return None

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pelanggan WHERE id_pelanggan = %s", (keyword,))
        conn.commit()
        jumlah = cursor.rowcount
        cursor.close()
        return jumlah

    except Exception:
        conn.rollback()
        return False     

    finally:
        conn.close()