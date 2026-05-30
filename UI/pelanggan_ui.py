from UI.clear_screen import clear_screen
from tabulate import tabulate
from Fungsi.pelanggan import tampilkan_pelanggan, cari_pelanggan, get_pelanggan_exact, tambah_pelanggan, edit_pelanggan, hapus_pelanggan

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
            menu_edit_pelanggan()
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
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "CARI PELANGGAN")
        print("=" * 60)

        keyword = input("\nMasukkan nama, ID, atau email: ").strip()
        if not keyword:
            input("\n❌ Input tidak boleh kosong! Tekan Enter...")
            continue  

        hasil = cari_pelanggan(keyword)

        print("=" * 60)
        print(" " * 18 + "HASIL PENCARIAN")
        print("=" * 60)

        if hasil is None:
            input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        elif not hasil:
            print("\n  Tidak ada data ditemukan.")
        else:
            _tampilkan_tabel(hasil)

        lanjut = input("\nCari lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

def menu_tambah():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 16 + "TAMBAH PELANGGAN BARU")
        print("=" * 60)

        nama       = input("\nNama       : ").strip()
        alamat     = input("Alamat     : ").strip()
        no_telepon = input("No. Telepon: ").strip()
        email      = input("Email      : ").strip()

        if not all([nama, alamat, no_telepon, email]):
            print("\n❌ Semua field harus diisi!")
            lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue  

        try:
            id_baru = tambah_pelanggan(nama, alamat, no_telepon, email)

            if id_baru is None:
                print("\n❌ Gagal terhubung ke database!")
            else:
                print(f"\n✅ Pelanggan berhasil ditambahkan! (ID: {id_baru})")

        except Exception as e:
            pesan = str(e).lower()
            if "duplicate" in pesan:
                print("\n❌ Email atau data sudah terdaftar!")
            else:
                print(f"\n❌ Gagal menambahkan data: {e}")

        lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

def menu_edit_pelanggan():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 20 + "EDIT PELANGGAN")
        print("=" * 60)

        id_pelanggan = input("\nMasukkan ID pelanggan yang akan diedit: ").strip()
        if not id_pelanggan:
            print("\n❌ ID tidak boleh kosong! Tekan Enter...")
            lanjut = input("\nIngin mencoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue 

        # Cek dulu apakah ID ada
        hasil = get_pelanggan_exact(id_pelanggan)
        if hasil is None:
            input("\n❌ Gagal terhubung ke database! Tekan Enter...")
            return
        if not hasil:
            input(f"\n❌ Pelanggan dengan ID '{id_pelanggan}' tidak ditemukan!")
            lanjut = input("\nIngin mencoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue 

        # Tampilkan data saat ini
        print("\nData saat ini:")
        print(tabulate(hasil, headers=["ID", "Nama", "Alamat", "No. Telepon", "Email"],
                    tablefmt="simple", maxcolwidths=25))

        # Kosongkan = tidak diubah
        print("\nKosongkan field jika tidak ingin mengubahnya.\n")
        nama       = input("Nama baru       : ").strip() or None
        alamat     = input("Alamat baru     : ").strip() or None
        no_telepon = input("No. Telepon baru: ").strip() or None
        email      = input("Email baru      : ").strip() or None

        try:
            jumlah = edit_pelanggan(id_pelanggan, nama, alamat, no_telepon, email)

            if jumlah is None:
                input("\n❌ Gagal terhubung ke database! Tekan Enter...")
            elif jumlah == 0:
                input("\n⚠️  Tidak ada data yang berubah. Tekan Enter...")
            else:
                print(f"\n✅ Data pelanggan ID {id_pelanggan} berhasil diupdate!")
                input("\nTekan Enter untuk kembali...")

        except ValueError as e:
            # Tidak ada field yang diisi
            input(f"\n⚠️  {e} Tekan Enter...")
        except Exception as e:
            pesan = str(e).lower()
            if "duplicate" in pesan:
                input("\n❌ Email sudah digunakan pelanggan lain! Tekan Enter...")
            else:
                input(f"\n❌ Gagal mengupdate data: {e}\n")

        lanjut = input("\nIngin edit pelanggan lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

def menu_hapus():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "HAPUS PELANGGAN")
        print("=" * 60)

        keyword = input("\nMasukkan ID, Nama, atau Email pelanggan: ").strip()
        if not keyword:
            print("\n❌ Input tidak boleh kosong! Tekan Enter...")
            lanjut = input("\nIngin mencari lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                continue

        # Preview data
        hasil = get_pelanggan_exact(keyword)

        if hasil is None:
            input("\n❌ Gagal terhubung ke database! Tekan Enter...")
            return
        if not hasil:
            print(f"\n❌ Tidak ditemukan pelanggan dengan keyword: '{keyword}'")
            lanjut = input("\nIngin mencari lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                continue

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
        
        lanjut = input("\nIngin hapus data lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break