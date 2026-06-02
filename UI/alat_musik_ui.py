from tabulate import tabulate
from Fungsi.alat_musik import *
from UI.clear_screen import clear_screen

HEADER = ["ID", "Nama Alat", "Jenis", "Harga Sewa/Hari", "Status"]
STATUS_MAP = {"1": True, "2": False}
STATUS_LABEL = {"1": "Tersedia", "2": "Tidak Tersedia"}


def _tampilkan_tabel(hasil):
    """Helper: cetak tabel dari list of tuple."""
    data_display = []
    for baris in hasil:
        # Konversi status True/False jadi teks
        baris = list(baris)
        baris[-1] = "Tersedia" if baris[-1] else "Tidak Tersedia"
        data_display.append(baris)
    print(tabulate(data_display, headers=HEADER, tablefmt="simple", maxcolwidths=25))
    print(f"\n  Total: {len(hasil)} alat")


# ─────────────────────────────────────────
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

        if pilihan == "1":
            tampilkan_semua_alat()
        elif pilihan == "2":
            tampilkan_alat_tersedia()
        elif pilihan == "3":
            tambah_alat_menu()
        elif pilihan == "4":
            edit_alat_menu()
        elif pilihan == "5":
            hapus_alat_menu()
        elif pilihan == "6":
            ubah_status_menu()
        elif pilihan == "0":
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")


# ─────────────────────────────────────────
def tampilkan_semua_alat():
    clear_screen()
    print("\n" + "=" * 60)
    print(" " * 18 + "DAFTAR SEMUA ALAT MUSIK")
    print("=" * 60)

    hasil = tampil_alat_musik()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Tidak ada data alat musik.")
        input("\nTekan Enter untuk kembali...")
    else:
        _tampilkan_tabel(hasil)
        input("\nTekan Enter untuk kembali...")


# ─────────────────────────────────────────
def tampilkan_alat_tersedia():
    clear_screen()
    print("\n" + "=" * 60)
    print(" " * 20 + "ALAT MUSIK TERSEDIA")
    print("=" * 60)

    hasil = cari_alat_tersedia()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Tidak ada alat yang tersedia saat ini.")
        input("\nTekan Enter untuk kembali...")
    else:
        _tampilkan_tabel(hasil)
        input("\nTekan Enter untuk kembali...")


# ─────────────────────────────────────────
def tambah_alat_menu():
    while True:
        clear_screen()
        print("\n" + "=" * 60)
        print(" " * 18 + "TAMBAH ALAT MUSIK BARU")
        print("=" * 60)

        nama_alat  = input("\nNama Alat        : ").strip()
        jenis      = input("Jenis            : ").strip()
        harga_sewa = input("Harga Sewa/Hari  : ").strip()

        if not all([nama_alat, jenis, harga_sewa]):
            print("\n❌ Semua field harus diisi!")
            lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if not harga_sewa.isdigit():
            print("\n❌ Harga sewa harus berupa angka!")
            lanjut = input("\nTambah lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        try:
            id_baru = tambah_alat_musik(nama_alat, jenis, int(harga_sewa), True)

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
        print("\n" + "=" * 60)
        print(" " * 22 + "EDIT ALAT MUSIK")
        print("=" * 60)

        id_alat = input("\nMasukkan ID alat yang akan diedit: ").strip()
        if not id_alat:
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = cari_alat_by_id(id_alat)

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
        _tampilkan_tabel(hasil)

        print("\nIsi semua field berikut.\n")
        nama       = input("Nama Alat        : ").strip()
        jenis      = input("Jenis            : ").strip()
        harga_sewa = input("Harga Sewa/Hari  : ").strip()

        if not all([nama, jenis, harga_sewa]):
            print("\n❌ Semua field harus diisi!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if harga_sewa and not harga_sewa.isdigit():
            print("\n❌ Harga sewa harus berupa angka!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        try:
            jumlah = edit_alat_musik(
                id_alat, nama, jenis,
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
            print(f"\n❌ Gagal mengupdate data: {e}")

        lanjut = input("\nEdit alat lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

def hapus_alat_menu():
    while True:
        clear_screen()
        print("\n" + "=" * 60)
        print(" " * 22 + "HAPUS ALAT MUSIK")
        print("=" * 60)

        id_alat = input("\nMasukkan ID alat yang akan dihapus: ").strip()
        if not id_alat:
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = cari_alat_by_id(id_alat)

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

        print(f"\n⚠️  Data yang akan dihapus:\n")
        _tampilkan_tabel(hasil)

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

        try:
            jumlah = hapus_alatmusik(id_alat)

            if jumlah is None:
                print("\n❌ Gagal terhubung ke database!")
            else:
                print(f"\n✅ Berhasil menghapus {jumlah} data alat musik.")

        except Exception as e:
            print(f"\n❌ Gagal menghapus data: {e}")

        lanjut = input("\nHapus alat lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

def ubah_status_menu():
    while True:
        clear_screen()
        print("\n" + "=" * 60)
        print(" " * 18 + "UBAH STATUS ALAT MUSIK")
        print("=" * 60)

        id_alat = input("\nMasukkan ID alat: ").strip()
        if not id_alat:
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = cari_alat_by_id(id_alat)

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
        _tampilkan_tabel(hasil)

        print("\nPilih status baru:")
        print("  [1] Tersedia")
        print("  [2] Tidak Tersedia")

        pilihan = input("\nPilih [1-2]: ").strip()
        if pilihan not in STATUS_MAP:
            print("\n❌ Pilihan tidak valid!")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        try:
            jumlah = ubah_status(id_alat, STATUS_MAP[pilihan])

            if jumlah is None:
                print("\n❌ Gagal terhubung ke database!")
            elif jumlah == 0:
                print("\n⚠️  Status tidak berubah.")
            else:
                print(f"\n✅ Status alat ID {id_alat} berhasil diubah ke '{STATUS_LABEL[pilihan]}'!")

        except Exception as e:
            print(f"\n❌ Gagal mengubah status: {e}")

        lanjut = input("\nUbah status lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break