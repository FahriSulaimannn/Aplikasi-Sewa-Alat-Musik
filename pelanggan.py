from conn import get_db_connection

def tampilkan_semua_pelanggan():
    conn = get_db_connection()
    if conn is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    
    cursor = conn.cursor()
    sql = "SELECT * FROM pelanggan"
    cursor.execute(sql)
    hasil = cursor.fetchall()

    print("=" * 60)
    print(" " * 18 + "DAFTAR PELANGGAN")
    print("=" * 60)
    
    if not hasil:
        print("\nTidak ada data pelanggan.")
    else:
        for pelanggan in hasil:
            print(f"\nID: {pelanggan[0]}")
            print(f"Nama: {pelanggan[1]}")
            print(f"Alamat: {pelanggan[2]}")
            print(f"No. Telepon: {pelanggan[3]}")
            print(f"Email: {pelanggan[4]}")
            print("-" * 60)
    
    cursor.close()
    conn.close()

    input("\nTekan Enter untuk kembali...")
    return 

def tambah_pelanggan(id_pelanggan, nama, alamat, no_telepon, email):
    conn = get_db_connection()
    if conn is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    
    cursor = conn.cursor()
    sql = """
    INSERT INTO pelanggan (id_pelanggan, nama, alamat, no_telepon, email)
    VALUES (%s, %s, %s, %s, %s)
    """
    data = (id_pelanggan, nama, alamat, no_telepon, email)
    cursor.execute(sql, data)
    conn.commit()
    print("Data pelanggan berhasil ditambahkan")
    cursor.close()
    conn.close()