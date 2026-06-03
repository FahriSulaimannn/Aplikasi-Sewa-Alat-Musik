from UI.clear_screen import clear_screen
from tabulate import tabulate
from Fungsi.pengembalian import (
    cari_transaksi_aktif, 
    get_detail_transaksi_lengkap, 
    hitung_denda, 
    selesaikan_pengembalian
)
from Fungsi.alat_musik import ubah_status_banyak_alat

def menu_pengembalian():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "MENU PENGEMBALIAN ALAT")
        print("=" * 60)
        print("\n  [1] Cari & Proses Pengembalian")
        print("  [0] Kembali ke Menu Utama")
        print("=" * 60)

        pilihan = input("\nPilih [0-1]: ").strip()

        if pilihan == "1":
            _proses_pengembalian_ui()
        elif pilihan == "0":
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")


def _proses_pengembalian_ui():
    clear_screen()
    print("=" * 60)
    print(" " * 15 + "PROSES PENGEMBALIAN TRANSAKSI")
    print("=" * 60)

    # STEP 1: Cari Transaksi
    keyword = input("\nMasukkan Nama/No. Telp Pelanggan (Kosongkan untuk tampil semua): ").strip()
    data_aktif = cari_transaksi_aktif(keyword)

    if data_aktif is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    
    if not data_aktif:
        input("\n⚠️  Tidak ada transaksi aktif yang ditemukan. Tekan Enter...")
        return

    # Tampilkan tabel transaksi aktif
    print("\nDaftar Transaksi Aktif (Belum Selesai):")
    tabel_aktif = []
    for row in data_aktif:
        tabel_aktif.append([
            row['id_transaksi'], 
            row['nama'], 
            row['no_telepon'], 
            row['tanggal_mulai'], 
            row['tanggal_pengembalian']
        ])
    
    print(tabulate(tabel_aktif, headers=["ID Transaksi", "Pelanggan", "Telepon", "Tgl Pinjam", "Tenggat Waktu"], tablefmt="simple"))

    # STEP 2: Pilih Transaksi
    id_pilihan = input("\nMasukkan ID Transaksi yang akan dikembalikan (atau 'b' untuk batal): ").strip()
    
    if id_pilihan.lower() == 'b' or not id_pilihan.isdigit():
        return

    # STEP 3: Ambil Detail & Hitung Tagihan
    detail = get_detail_transaksi_lengkap(id_pilihan)
    
    if not detail:
        input("\n❌ ID Transaksi tidak valid atau tidak ditemukan! Tekan Enter...")
        return

    # Kalkulasi final
    total_subtotal = detail['total_subtotal']
    tenggat_waktu = detail['tanggal_pengembalian']
    denda = hitung_denda(tenggat_waktu)
    total_tagihan = total_subtotal + denda

    # STEP 4: Tampilkan Rincian Tagihan
    clear_screen()
    print("=" * 60)
    print(" " * 22 + "NOTA PENGEMBALIAN")
    print("=" * 60)
    print(f"  ID Transaksi : {detail['id_transaksi']}")
    print(f"  Pelanggan    : {detail['nama_pelanggan']} ({detail['no_telepon']})")
    print(f"  Batas Waktu  : {tenggat_waktu}")
    print("\n  Alat yang disewa:")
    
    tabel_alat = []
    for alat in detail['alat_list']:
        tabel_alat.append([
            alat['nama_alat'], 
            f"Rp {alat['harga_sewa']:,}", 
            f"{alat['jumlah_hari']} hari", 
            f"Rp {alat['subtotal']:,}"
        ])
    print(tabulate(tabel_alat, headers=["Nama Alat", "Harga/Hari", "Durasi", "Subtotal"], tablefmt="simple", stralign="left"))
    
    print("-" * 60)
    print(f"  Subtotal Alat  : Rp {total_subtotal:,}")
    print(f"  Denda Telat    : Rp {denda:,}")
    print("=" * 60)
    print(f"  TOTAL TAGIHAN  : Rp {total_tagihan:,}")
    print("=" * 60)

    # STEP 5: Konfirmasi Pembayaran & Selesaikan
    konfirmasi = input("\nPelanggan sudah membayar total tagihan? (y/t): ").strip().lower()
    if konfirmasi == 'y':
        print("\nMemproses penyelesaian transaksi...")
        
        # 1. Update tabel Transaksi dulu (asumsi fungsi ini HANYA update denda/total di pengembalian.py)
        sukses = selesaikan_pengembalian(detail['id_transaksi'], denda, total_tagihan)
        
        if sukses:
            # 2. Jika transaksi sukses disimpan, baru kita kumpulkan ID alatnya
            #    Kita ambil 'id_alatFK' dari setiap alat yang ada di detail_list
            ids_alat = [alat['id_alatFK'] for alat in detail['alat_list']]
            
            # 3. Panggil fungsi ubah status dari UI (True = 1 = Tersedia)
            ubah_status_banyak_alat(True, ids_alat)
            
            print("✅ Transaksi berhasil diselesaikan! Status alat kembali 'Tersedia'.")
        else:
            print("❌ Terjadi kesalahan saat menyimpan data ke database Transaksi.")
            
        input("\nTekan Enter untuk kembali...")
    else:
        print("\n⚠️  Proses pengembalian dibatalkan.")
        input("Tekan Enter untuk kembali...")