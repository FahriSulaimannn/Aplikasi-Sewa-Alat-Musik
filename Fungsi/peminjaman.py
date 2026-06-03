from conn import get_db_connection

# ══════════════════════════════════════════════
# FUNGSI 1 — Tampil semua transaksi
# ══════════════════════════════════════════════
def tampil_transaksi():
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transaksi")
    hasil = cursor.fetchall()
    cursor.close()
    conn.close()
    return hasil


# ══════════════════════════════════════════════
# FUNGSI 2 — Buat header transaksi
# PERBAIKAN: tambah parameter tgl_kembali
# ══════════════════════════════════════════════
def tambah_transaksi(id_pelangganFK, tanggal_mulai, tanggal_kembali):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    sql = """
        INSERT INTO transaksi (id_pelangganFK, tanggal_mulai, tanggal_pengembalian, denda, total_biaya)
        VALUES (%s, %s, %s, 0, 0)
    """
    data = (id_pelangganFK, tanggal_mulai, tanggal_kembali)

    cursor.execute(sql, data)
    conn.commit()
    id_baru = cursor.lastrowid  # ambil SEBELUM close
    cursor.close()
    conn.close()
    return id_baru


# ══════════════════════════════════════════════
# FUNGSI 3 — Tambah detail transaksi per alat
# PERBAIKAN:
#   - Hapus id_detail (AUTO_INCREMENT)
#   - Tambah jumlah_hari
#   - Urutan close diperbaiki
# ══════════════════════════════════════════════
def tambah_detail_transaksi(id_transaksiFk, id_alatFK, harga_sewa, jumlah_hari, subtotal):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    sql = """
        INSERT INTO detail_transaksi 
            (id_transaksiFk, id_alatFK, harga_sewa, jumlah_hari, subtotal)
        VALUES (%s, %s, %s, %s, %s)
    """
    data = (id_transaksiFk, id_alatFK, harga_sewa, jumlah_hari, subtotal)

    cursor.execute(sql, data)
    conn.commit()
    id_baru = cursor.lastrowid  
    cursor.close()              
    conn.close()                
    return id_baru


# ══════════════════════════════════════════════
# FUNGSI 4 — Ambil id alat dari transaksi
# PERBAIKAN: nama kolom SQL diperbaiki
# ══════════════════════════════════════════════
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


# ══════════════════════════════════════════════
# FUNGSI 5 — Update total biaya transaksi
# PERBAIKAN: fungsi ini sebelumnya tidak ada
# ══════════════════════════════════════════════
def update_total_transaksi(id_transaksi, total_biaya):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    sql = """
        UPDATE transaksi
        SET total_biaya = %s
        WHERE id_transaksi = %s
    """
    cursor.execute(sql, (total_biaya, id_transaksi))
    conn.commit()
    cursor.close()
    conn.close()


# ══════════════════════════════════════════════
# FUNGSI 6 — Batalkan transaksi
# PERBAIKAN: nama kolom SQL diperbaiki
# ══════════════════════════════════════════════
def batalkan_transaksi(id_transaksi):
    conn = get_db_connection()
    if conn is None:
        return None

    cursor = conn.cursor()

    # Hapus detail dulu (child), baru header (parent)
    cursor.execute(
        "DELETE FROM detail_transaksi WHERE id_transaksiFk = %s",
        (id_transaksi,)
    )
    cursor.execute(
        "DELETE FROM transaksi WHERE id_transaksi = %s",
        (id_transaksi,)
    )
    conn.commit()
    jumlah = cursor.rowcount
    cursor.close()
    conn.close()
    return jumlah