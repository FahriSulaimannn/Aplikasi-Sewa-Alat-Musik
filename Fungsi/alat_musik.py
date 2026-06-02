from conn import get_db_connection

def tampil_alat_musik():
    conn = get_db_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor()
    
    sql = """SELECT * FROM alat_musik"""

    cursor.execute(sql)
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def cari_alat_by_id(id_alat):
    conn = get_db_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor()

    sql = """SELECT * FROM alat_musik WHERE id_alat = %s"""

    cursor.execute(sql, (id_alat,))

    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def cari_alat_tersedia():
    conn = get_db_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor()

    sql = """SELECT * FROM alat_musik WHERE status = TRUE"""

    cursor.execute(sql)

    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil

def tambah_alat_musik(nama_alat, jenis, harga_sewa_perhari, status):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    sql = """INSERT INTO alat_musik (nama_alat, jenis, harga_sewa_perhari, status)
            VALUES (%s,%s,%s,%s)"""

    data = (nama_alat,jenis,harga_sewa_perhari,status)

    cursor.execute(sql,data)
    conn.commit()
    cursor.close()
    conn.close()
    return cursor.lastrowid


def edit_alat_musik(id_alat, nama, jenis, harga):
    conn = get_db_connection()
    if conn is None:
        return None
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE alat_musik SET nama_alat=%s, jenis=%s, harga_sewa_perhari=%s WHERE id_alat=%s",
        (nama, jenis, harga, id_alat)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return cursor.rowcount

def hapus_alatmusik(id_alat):
    db = get_db_connection()
    if db is None:
        return None

    cursor = db.cursor()

    sql = """DELETE FROM alat_musik WHERE id_alat=%s""" 

    cursor.execute(sql,(id_alat,))
    db.commit()
    cursor.close()
    db.close()
    return cursor.rowcount

def ubah_status(id_alat, status):
    db = get_db_connection()
    if db is None:
        return None
    
    cursor = db.cursor()

    sql = """UPDATE alat_musik SET status=%s WHERE id_alat=%s"""

    cursor.execute(sql,(status,id_alat))
    db.commit()
    cursor.close()
    db.close()
    return cursor.rowcount

def ubah_status_banyak_alat(status,ids):
    db = get_db_connection()
    if db is None:
        return None

    cursor = db.cursor()

    sql = f"""UPDATE alat_musik SET status=%s WHERE id_alat IN ({','.join(['%s']*len(ids))})"""

    data = [status] + ids

    cursor.execute(sql,data)
    db.commit()
    cursor.close()  
    db.close()
    print("status berhasil diubah")
