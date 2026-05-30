from UI.clear_screen import clear_screen
from tabulate import tabulate

HEADER_ALAT = ["ID", "Nama Alat", "Kategori", "Stok", "Harga Sewa", "Status"]

def menu_kelola_alat():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "KELOLA ALAT MUSIK")
        print("=" * 60)
        print("\n  [1] Tampilkan Semua Alat")
        print("  [2] Tampilkan Alat Tersedia")
        print("  [3] Tambah Alat Baru")
        print("  [4] Edit Alat")
        print("  [5] Hapus Alat")
        print("  [6] Ubah Status Alat")
        print("  [0] Kembali")
        print("=" * 60)
        
        pilihan = input("\nPilih [0-6]: ").strip()
        
        if pilihan == '1':
            tampilkan_semua_alat()
        elif pilihan == '2':
            tampilkan_alat_tersedia_menu()
        elif pilihan == '3':
            tambah_alat_menu()
        elif pilihan == '4':
            edit_alat_menu()
        elif pilihan == '5':
            hapus_alat_menu()
        elif pilihan == '6':
            ubah_status_alat_menu()
        elif pilihan == '0':
            break

def _tampilkan_tabel_alat(hasil):
    print(tabulate(hasil, headers=HEADER_ALAT, tablefmt="simple", maxcolwidths=20))
    print(f"\n  Total: {len(hasil)} alat")

# ─────────────────────────────────────────
def tampilkan_semua_alat():
    clear_screen()
    print("=" * 70)
    print(" " * 25 + "DAFTAR SEMUA ALAT MUSIK")
    print("=" * 70)

    hasil = get_semua_alat()  # ← nanti diisi

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Tidak ada data alat musik.")
        input("\nTekan Enter untuk kembali...")
    else:
        _tampilkan_tabel_alat(hasil)
        input("\nTekan Enter untuk kembali...")

# ─────────────────────────────────────────
def tampilkan_alat_tersedia_menu():
    clear_screen()
    print("=" * 70)
    print(" " * 23 + "DAFTAR ALAT MUSIK TERSEDIA")
    print("=" * 70)

    hasil = get_alat_tersedia()  # ← nanti diisi

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Tidak ada alat yang tersedia saat ini.")
        input("\nTekan Enter untuk kembali...")
    else:
        _tampilkan_tabel_alat(hasil)
        input("\nTekan Enter untuk kembali...")

# ─────────────────────────────────────────
def tambah_alat_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "TAMBAH ALAT MUSIK BARU")
        print("=" * 60)

        nama_alat  = input("\nNama Alat   : ").strip()
        kategori   = input("Kategori    : ").strip()
        stok       = input("Stok        : ").strip()
        harga_sewa = input("Harga Sewa  : ").strip()

        if not all([nama_alat, kategori, stok, harga_sewa]):
            print("\n❌ Semua field harus diisi!")
            lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if not stok.isdigit() or not harga_sewa.isdigit():
            print("\n❌ Stok dan Harga Sewa harus berupa angka!")
            lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        try:
            id_baru = tambah_alat(nama_alat, kategori, int(stok), int(harga_sewa))  # ← nanti diisi

            if id_baru is None:
                print("\n❌ Gagal terhubung ke database!")
            else:
                print(f"\n✅ Alat musik berhasil ditambahkan! (ID: {id_baru})")

        except Exception as e:
            pesan = str(e).lower()
            if "duplicate" in pesan:
                print("\n❌ Alat musik sudah terdaftar!")
            else:
                print(f"\n❌ Gagal menambahkan data: {e}")

        lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

# ─────────────────────────────────────────
def edit_alat_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 20 + "EDIT ALAT MUSIK")
        print("=" * 60)

        id_alat = input("\nMasukkan ID alat yang akan diedit: ").strip()
        if not id_alat:
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = get_alat_exact(id_alat)  # ← nanti diisi

        if hasil is None:
            print("\n❌ Gagal terhubung ke database!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if not hasil:
            print(f"\n❌ Alat dengan ID '{id_alat}' tidak ditemukan!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        print("\nData saat ini:")
        print(tabulate(hasil, headers=HEADER_ALAT, tablefmt="simple", maxcolwidths=20))

        print("\nKosongkan field jika tidak ingin mengubahnya.\n")
        nama_alat  = input("Nama Alat baru  : ").strip() or None
        kategori   = input("Kategori baru   : ").strip() or None
        stok       = input("Stok baru       : ").strip() or None
        harga_sewa = input("Harga Sewa baru : ").strip() or None

        if stok and not stok.isdigit():
            print("\n❌ Stok harus berupa angka!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if harga_sewa and not harga_sewa.isdigit():
            print("\n❌ Harga Sewa harus berupa angka!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        try:
            jumlah = edit_alat(  # ← nanti diisi
                id_alat, nama_alat, kategori,
                int(stok) if stok else None,
                int(harga_sewa) if harga_sewa else None
            )

            if jumlah is None:
                print("\n❌ Gagal terhubung ke database!")
            elif jumlah == 0:
                print("\n⚠️  Tidak ada data yang berubah.")
            else:
                print(f"\n✅ Data alat ID {id_alat} berhasil diupdate!")

        except ValueError as e:
            print(f"\n⚠️  {e}")
        except Exception as e:
            pesan = str(e).lower()
            if "duplicate" in pesan:
                print("\n❌ Nama alat sudah terdaftar!")
            else:
                print(f"\n❌ Gagal mengupdate data: {e}")

        lanjut = input("\nEdit alat lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

# ─────────────────────────────────────────
def hapus_alat_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 20 + "HAPUS ALAT MUSIK")
        print("=" * 60)

        keyword = input("\nMasukkan ID atau Nama alat: ").strip()
        if not keyword:
            print("\n❌ Input tidak boleh kosong!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = get_alat_exact(keyword)  # ← nanti diisi

        if hasil is None:
            print("\n❌ Gagal terhubung ke database!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if not hasil:
            print(f"\n❌ Tidak ditemukan alat dengan keyword: '{keyword}'")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        print(f"\n⚠️  Ditemukan {len(hasil)} data yang cocok:\n")
        _tampilkan_tabel_alat(hasil)

        # Konfirmasi 1
        print("\n" + "!" * 60)
        if input("Yakin ingin menghapus? (ya/tidak): ").strip().lower() != "ya":
            print("\n✅ Penghapusan dibatalkan.")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        # Konfirmasi 2
        print("\n" + "!" * 60)
        print("⚠️  PERINGATAN: Tindakan ini tidak dapat dibatalkan!")
        if input('Ketik "HAPUS" untuk mengkonfirmasi: ').strip() != "HAPUS":
            print("\n✅ Penghapusan dibatalkan.")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        jumlah = hapus_alat(keyword)  # ← nanti diisi

        if jumlah is None:
            print("\n❌ Gagal terhubung ke database!")
        else:
            print(f"\n✅ Berhasil menghapus {jumlah} data alat musik.")

        lanjut = input("\nHapus alat lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

# ─────────────────────────────────────────
def ubah_status_alat_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "UBAH STATUS ALAT MUSIK")
        print("=" * 60)

        id_alat = input("\nMasukkan ID alat: ").strip()
        if not id_alat:
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = get_alat_exact(id_alat)  # ← nanti diisi

        if hasil is None:
            print("\n❌ Gagal terhubung ke database!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if not hasil:
            print(f"\n❌ Alat dengan ID '{id_alat}' tidak ditemukan!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        print("\nData saat ini:")
        print(tabulate(hasil, headers=HEADER_ALAT, tablefmt="simple", maxcolwidths=20))

        print("\nPilih status baru:")
        print("  [1] Tersedia")
        print("  [2] Dipinjam")
        print("  [3] Rusak")

        pilihan_status = input("\nPilih [1-3]: ").strip()
        status_map = {"1": "Tersedia", "2": "Dipinjam", "3": "Rusak"}

        if pilihan_status not in status_map:
            print("\n❌ Pilihan tidak valid!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        status_baru = status_map[pilihan_status]

        try:
            jumlah = ubah_status_alat(id_alat, status_baru)  # ← nanti diisi

            if jumlah is None:
                print("\n❌ Gagal terhubung ke database!")
            elif jumlah == 0:
                print("\n⚠️  Status tidak berubah.")
            else:
                print(f"\n✅ Status alat ID {id_alat} berhasil diubah ke '{status_baru}'!")

        except Exception as e:
            print(f"\n❌ Gagal mengubah status: {e}")

        lanjut = input("\nUbah status alat lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break