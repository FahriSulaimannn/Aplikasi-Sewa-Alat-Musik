from UI.clear_screen import clear_screen
from tabulate import tabulate
from Fungsi.pelanggan import tampilkan_pelanggan, cari_pelanggan, get_pelanggan_exact, hapus_pelanggan

HEADER = ["ID", "Nama", "Alamat", "No. Telepon", "Email"]

def menu_kelola_pelanggan():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "KELOLA PELANGGAN")
        print("=" * 60)
        print("\n  [1] Tampilkan Semua Pelanggan")
        print("  [2] Cari Pelanggan")
        print("  [3] Tambah Pelanggan Baru")
        print("  [4] Edit Pelanggan")
        print("  [5] Hapus Pelanggan")
        print("  [0] Kembali")
        print("=" * 60)
        
        pilihan = input("\nPilih [0-5]: ").strip()
        
        if pilihan == '1':
            menu_tampilkan_semua()
        elif pilihan == '2':
            menu_cari()
        elif pilihan == '3':
            menu_tambah()
        elif pilihan == '4':
            edit_pelanggan_menu()
        elif pilihan == '5':
            menu_hapus()
        elif pilihan == '0':
            break

def _tampilkan_tabel(hasil):
    """Helper: cetak tabel dari list of tuple."""
    print(tabulate(hasil, headers=HEADER, tablefmt="simple", maxcolwidths=25))
    print(f"\n  Total: {len(hasil)} pelanggan")

def menu_tampilkan_semua():
    clear_screen()
    print("=" * 75)
    print(" " * 28 + "DAFTAR PELANGGAN")
    print("=" * 75)

    hasil = tampilkan_pelanggan()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Tidak ada data pelanggan.")
        input("\nTekan Enter untuk kembali...")
    else:
        _tampilkan_tabel(hasil)
        input("\nTekan Enter untuk kembali...")

def menu_cari():
    clear_screen()
    print("=" * 60)
    print(" " * 18 + "CARI PELANGGAN")
    print("=" * 60)

    keyword = input("\nMasukkan nama, ID, atau email: ").strip()
    if not keyword:
        input("\n❌ Input tidak boleh kosong! Tekan Enter...")
        return

    hasil = cari_pelanggan(keyword)

    print("=" * 60)
    print(" " * 18 + "HASIL PENCARIAN")
    print("=" * 60)

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Tidak ada data ditemukan.")
        input("\nTekan Enter untuk kembali...")
    else:
        _tampilkan_tabel(hasil)
        input("\nTekan Enter untuk kembali...")

def menu_hapus():
    clear_screen()
    print("=" * 60)
    print(" " * 18 + "HAPUS PELANGGAN")
    print("=" * 60)

    keyword = input("\nMasukkan ID, Nama, atau Email pelanggan: ").strip()
    if not keyword:
        input("\n❌ Input tidak boleh kosong! Tekan Enter...")
        return

    # Preview data
    hasil = get_pelanggan_exact(keyword)

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    if not hasil:
        print(f"\n❌ Tidak ditemukan pelanggan dengan keyword: '{keyword}'")
        input("\nTekan Enter untuk kembali...")
        return

    print(f"\n⚠️  Ditemukan {len(hasil)} data yang cocok:\n")
    _tampilkan_tabel(hasil)

    # Konfirmasi 1
    print("\n" + "!" * 60)
    if input("Yakin ingin menghapus? (ya/tidak): ").strip().lower() != "ya":
        print("\n✅ Penghapusan dibatalkan.")
        input("\nTekan Enter untuk kembali...")
        return

    # Konfirmasi 2
    print("\n" + "!" * 60)
    print("⚠️  PERINGATAN: Tindakan ini tidak dapat dibatalkan!")
    if input('Ketik "HAPUS" untuk mengkonfirmasi: ').strip() != "HAPUS":
        print("\n✅ Penghapusan dibatalkan.")
        input("\nTekan Enter untuk kembali...")
        return

    jumlah = hapus_pelanggan(keyword)

    if jumlah is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    else:
        print(f"\n✅ Berhasil menghapus {jumlah} data pelanggan.")
        input("\nTekan Enter untuk kembali...")