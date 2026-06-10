import os
from datetime import date
from tabulate import tabulate
from L200250030 import *
from L200250031 import *
from L200250063 import *
from L200250058 import *
from L200250022 import *

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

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
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("\nIngin mencoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue 

        hasil = get_pelanggan_exact(id_pelanggan)
        if hasil is None:
            print("\n❌ Gagal terhubung ke database! Tekan Enter...")
            return
        if not hasil:
            print(f"\n❌ Pelanggan dengan ID '{id_pelanggan}' tidak ditemukan!")
            lanjut = input("\nIngin mencoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue 

        print("\nData saat ini:")
        print(tabulate(hasil, headers=["ID", "Nama", "Alamat", "No. Telepon", "Email"],
                    tablefmt="simple", maxcolwidths=25))

        print("\nKosongkan field jika tidak ingin mengubahnya.\n")
        nama       = input("Nama baru       : ").strip() or None
        alamat     = input("Alamat baru     : ").strip() or None
        no_telepon = input("No. Telepon baru: ").strip() or None
        email      = input("Email baru      : ").strip() or None

        try:
            jumlah = edit_pelanggan(id_pelanggan, nama, alamat, no_telepon, email)

            if jumlah is None:
                print("\n❌ Gagal terhubung ke database!")
            elif jumlah == 0:
                print("\n⚠️  Tidak ada data yang berubah.")
            else:
                print(f"\n✅ Data pelanggan ID {id_pelanggan} berhasil diupdate!")

        except ValueError as e:
            print(f"\n⚠️  {e}")
        except Exception as e:
            pesan = str(e).lower()
            if "duplicate" in pesan:
                print("\n❌ Email sudah digunakan pelanggan lain!")
            else:
                print(f"\n❌ Gagal mengupdate data: {e}\n")

        lanjut = input("\nIngin edit pelanggan lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

def menu_hapus():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 18 + "HAPUS PELANGGAN")
        print("=" * 60)

        keyword = input("\nMasukkan ID pelanggan: ").strip()
        if not keyword:
            print("\n❌ Input tidak boleh kosong! Tekan Enter...")
            lanjut = input("\nIngin mencari lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        hasil = get_pelanggan_exact(keyword)

        if hasil is None:
            input("\n❌ Gagal terhubung ke database! Tekan Enter...")
            return
        if not hasil:
            print(f"\n❌ Tidak ditemukan pelanggan dengan keyword: '{keyword}'")
            lanjut = input("\nIngin mencari lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        print(f"\n⚠️  Ditemukan {len(hasil)} data yang cocok:\n")
        _tampilkan_tabel(hasil)

        print("\n" + "!" * 60)
        if input("Yakin ingin menghapus? (ya/tidak): ").strip().lower() != "ya":
            print("\n✅ Penghapusan dibatalkan.")
            input("\nTekan Enter untuk kembali...")
            return

        print("\n" + "!" * 60)
        print("⚠️  PERINGATAN: Tindakan ini tidak dapat dibatalkan!")
        if input('Ketik "HAPUS" untuk mengkonfirmasi: ').strip() != "HAPUS":
            print("\n✅ Penghapusan dibatalkan.")
            input("\nTekan Enter untuk kembali...")
            return

        jumlah = hapus_pelanggan(keyword)

        if jumlah is None:
            input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        elif jumlah is False:
            print("\n❌ Pelanggan tidak dapat dihapus karena masih memiliki riwayat transaksi.")
            input("\nTekan Enter untuk kembali...")
        else:
            print(f"\n✅ Berhasil menghapus {jumlah} data pelanggan.")
        
        lanjut = input("\nIngin hapus data lagi? (y/t): ").strip().lower()
        if lanjut != "y":
            break

# ================= ALAT MUSIK =================

HEADER_ALAT = ["ID", "Nama Alat", "Jenis", "Harga Sewa/Hari", "Status"]
STATUS_MAP = {"1": True, "2": False}
STATUS_LABEL = {"1": "Tersedia", "2": "Tidak Tersedia"}


def _tampilkan_tabel_alat(hasil):
    """Helper: cetak tabel dari list of tuple."""
    data_display = []
    for baris in hasil:
        baris = list(baris)
        baris[-1] = "Tersedia" if baris[-1] else "Tidak Tersedia"
        data_display.append(baris)
    print(tabulate(data_display, headers=HEADER_ALAT, tablefmt="simple", maxcolwidths=25))
    print(f"\n  Total: {len(hasil)} alat")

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
        _tampilkan_tabel_alat(hasil)
        input("\nTekan Enter untuk kembali...")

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
        _tampilkan_tabel_alat(hasil)
        input("\nTekan Enter untuk kembali...")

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
        _tampilkan_tabel_alat(hasil)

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
        _tampilkan_tabel_alat(hasil)

        print("\n" + "!" * 60)
        if input("Yakin ingin menghapus? (ya/tidak): ").strip().lower() != "ya":
            print("\n✅ Penghapusan dibatalkan.")
            lanjut = input("\nCoba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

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

        except ValueError:
            print(f"\n❌ Gagal menghapus data alat musik: Alat mungkin sedang dipinjam.")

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

        if not hasil[0][-1]:
            print(f"\n⚠️  Peringatan: Alat ID '{id_alat}' saat ini berstatus 'Tidak Tersedia'.")
            print("   Alat mungkin sedang dipinjam atau dalam perbaikan.")
            konfirmasi = input("   Tetap ingin mengubah status? (y/t): ").strip().lower()
            if konfirmasi != "y":
                lanjut = input("\nCoba alat lain? (y/t): ").strip().lower()
                if lanjut != "y":
                    break
                continue

        print("\nData saat ini:")
        _tampilkan_tabel_alat(hasil)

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

# =================== PEMINJAMAN =================

def _tampilkan_tabel_peminjaman(hasil):
    _tampilkan_tabel_alat(hasil)

def buat_transaksi_menu():
    clear_screen()
    print("=" * 60)
    print(" " * 20 + "BUAT TRANSAKSI BARU")
    print("=" * 60)

    print("\n── STEP 1: DATA PELANGGAN ──")
    nama = input("Nama pelanggan / ID: ").strip()
    if not nama:
        input("\n❌ Nama tidak boleh kosong! Tekan Enter...")
        return

    hasil_cari = cari_pelanggan(nama)

    id_pelanggan    = None  
    pelanggan_baru  = None   

    if hasil_cari:
        print("\nPelanggan ditemukan:")
        print(tabulate(hasil_cari,
                       headers=["ID", "Nama", "Alamat", "Telepon", "Email"],
                       tablefmt="simple", maxcolwidths=25))
        pilih = input("\nGunakan pelanggan ini? (y/t): ").strip().lower()

        if pilih == "y":
            id_pelanggan = hasil_cari[0][0]
        else:
            pelanggan_baru = _input_data_pelanggan_baru(nama)
            if pelanggan_baru is None:
                return
    else:
        print(f"\n  Pelanggan '{nama}' belum terdaftar.")
        pelanggan_baru = _input_data_pelanggan_baru(nama)
        if pelanggan_baru is None:
            return

    print("\n── STEP 2: PILIH ALAT MUSIK ──")
    alat_tersedia = cari_alat_tersedia()

    if not alat_tersedia:
        input("\n❌ Tidak ada alat yang tersedia! Tekan Enter...")
        return

    print("\nAlat musik yang tersedia:\n")
    _tampilkan_tabel_peminjaman(alat_tersedia)

    print("\nMasukkan ID alat (pisahkan koma jika lebih dari 1).")
    raw_ids = input("ID Alat: ").strip()

    if not raw_ids:
        input("\n❌ Harus memilih minimal 1 alat! Tekan Enter...")
        return

    parts = [x.strip() for x in raw_ids.split(",")]
    if not all(p.isdigit() for p in parts):
        input("\n❌ ID alat harus berupa angka! Tekan Enter...")
        return

    id_alat_dipilih = list(dict.fromkeys([int(p) for p in parts]))

    id_tersedia = [baris[0] for baris in alat_tersedia]
    tidak_valid = [i for i in id_alat_dipilih if i not in id_tersedia]
    if tidak_valid:
        input(f"\n❌ ID alat {tidak_valid} tidak tersedia! Tekan Enter...")
        return

    print("\n── STEP 3: TANGGAL SEWA ──")
    tgl_sewa_input = input("Tanggal sewa (YYYY-MM-DD) [Enter = hari ini]: ").strip()
    tgl_sewa = tgl_sewa_input if tgl_sewa_input else str(date.today())

    tgl_kembali = input("Tanggal kembali (YYYY-MM-DD): ").strip()
    if not tgl_kembali:
        input("\n❌ Tanggal kembali harus diisi! Tekan Enter...")
        return

    try:
        dari   = date.fromisoformat(tgl_sewa)
        sampai = date.fromisoformat(tgl_kembali)
        durasi = (sampai - dari).days
        if durasi <= 0:
            input("\n❌ Tanggal kembali harus setelah tanggal sewa! Tekan Enter...")
            return
    except ValueError:
        input("\n❌ Format tanggal salah! Gunakan YYYY-MM-DD. Tekan Enter...")
        return

    alat_map     = {baris[0]: baris for baris in alat_tersedia}
    detail_list  = []   
    ringkasan    = []   
    total_harga  = 0

    for id_alat in id_alat_dipilih:
        alat          = alat_map[id_alat]
        nama_alat     = alat[1]
        harga_perhari = alat[3]
        subtotal      = harga_perhari * durasi
        total_harga  += subtotal

        detail_list.append({
            'id_alat'  : id_alat,
            'nama_alat': nama_alat,
            'harga'    : harga_perhari,
            'durasi'   : durasi,
            'subtotal' : subtotal
        })

        ringkasan.append([
            id_alat,
            nama_alat,
            f"Rp {harga_perhari:,}",
            f"{durasi} hari",
            f"Rp {subtotal:,}"
        ])

    clear_screen()
    print("=" * 60)
    print(" " * 18 + "KONFIRMASI TRANSAKSI")
    print("=" * 60)

    if id_pelanggan:
        nama_tampil = hasil_cari[0][1]
        print(f"\n  Pelanggan  : {nama_tampil} (ID: {id_pelanggan})")
    else:
        print(f"\n  Pelanggan  : {pelanggan_baru['nama']} (BARU - belum terdaftar)")

    print(f"  Tgl Sewa   : {tgl_sewa}")
    print(f"  Tgl Kembali: {tgl_kembali}")
    print(f"  Durasi     : {durasi} hari")
    print()

    print(tabulate(ringkasan,
                   headers=["ID Alat", "Nama Alat", "Harga/Hari", "Durasi", "Subtotal"],
                   tablefmt="simple"))
    print("-" * 60)
    print(f"  {'TOTAL ESTIMASI':50} Rp {total_harga:,}")
    print("-" * 60)
    print("\n  ⚠️  Pembayaran final dilakukan saat pengembalian.")
    print("  ⚠️  Denda Rp 10.000/hari jika terlambat.")

    print()
    konfirmasi = input("Konfirmasi dan simpan transaksi? (y/t): ").strip().lower()

    if konfirmasi != "y":
        print("\n⚠️  Transaksi dibatalkan. Tidak ada data yang tersimpan.")
        input("\nTekan Enter untuk kembali...")
        return

    print("\nMenyimpan data...")

    if pelanggan_baru is not None:
        id_pelanggan = tambah_pelanggan(
            pelanggan_baru['nama'],
            pelanggan_baru['alamat'],
            pelanggan_baru['no_telepon'],
            pelanggan_baru['email']
        )
        if id_pelanggan is None:
            input("\n❌ Gagal menyimpan pelanggan! Tekan Enter...")
            return
        print(f"  ✅ Pelanggan '{pelanggan_baru['nama']}' disimpan (ID: {id_pelanggan})")

    id_transaksi, error = simpan_transaksi(
        id_pelanggan, tgl_sewa, tgl_kembali, detail_list
    )

    if error:
        input(f"\n❌ Transaksi gagal disimpan: {error}\nTekan Enter...")
        return

    for item in detail_list:
        print(f"  ✅ {item['nama_alat']} → status: Tidak Tersedia")

    print()
    print("=" * 60)
    print(f"  🎉 TRANSAKSI BERHASIL DISIMPAN!")
    print(f"     ID Transaksi : {id_transaksi}")
    print(f"     Total        : Rp {total_harga:,}")
    print("=" * 60)
    input("\nTekan Enter untuk kembali...")

def _input_data_pelanggan_baru(nama):
    print("\n  Lengkapi data pelanggan baru:")
    alamat     = input("  Alamat    : ").strip()
    no_telepon = input("  Telepon   : ").strip()
    email      = input("  Email     : ").strip()

    if not all([alamat, no_telepon, email]):
        input("\n❌ Semua field wajib diisi! Tekan Enter...")
        return None

    return {
        'nama'      : nama,
        'alamat'    : alamat,
        'no_telepon': no_telepon,
        'email'     : email
    }

def batalkan_transaksi_menu():
    while True:
        clear_screen()
        print("\n" + "=" * 60)
        print(" " * 20 + "BATALKAN TRANSAKSI")
        print("=" * 60)

        id_transaksi = input("\nMasukkan ID transaksi: ").strip()
        if not id_transaksi:
            print("\n❌ ID tidak boleh kosong!")
            lanjut = input("Coba lagi? (y/t): ").strip().lower()
            if lanjut != "y":
                break
            continue

        if input(f"\nYakin ingin membatalkan transaksi ID {id_transaksi}? (ya/tidak): ").strip().lower() != "ya":
            print("\n✅ Pembatalan dibatalkan.")
            input("\nTekan Enter untuk kembali...")
            return

        jumlah, error = batalkan_transaksi(id_transaksi)

        if error:
            print(f"\n❌ Gagal: {error}")
        elif jumlah == 0:
            print(f"\n❌ Transaksi ID '{id_transaksi}' tidak ditemukan!")
        else:
            print(f"\n✅ Transaksi ID {id_transaksi} berhasil dibatalkan.")

        lanjut = input("\nBatalkan transaksi lain? (y/t): ").strip().lower()
        if lanjut != "y":
            break

# ============ Pengembalian Alat ============

def menu_pengembalian():
    clear_screen()
    print("=" * 60)
    print(" " * 15 + "PROSES PENGEMBALIAN TRANSAKSI")
    print("=" * 60)

    keyword = input("\nMasukkan Nama/No. Telp Pelanggan (Kosongkan untuk tampil semua): ").strip()
    data_aktif = cari_transaksi_aktif(keyword)

    if data_aktif is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    
    if not data_aktif:
        input("\n⚠️  Tidak ada transaksi aktif yang ditemukan. Tekan Enter...")
        return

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

    id_pilihan = input("\nMasukkan ID Transaksi yang akan dikembalikan (atau 'b' untuk batal): ").strip()
    
    if id_pilihan.lower() == 'b' or not id_pilihan.isdigit():
        return

    detail = get_detail_transaksi_lengkap(id_pilihan)
    
    if not detail:
        input("\n❌ ID Transaksi tidak valid atau tidak ditemukan! Tekan Enter...")
        return

    total_subtotal = detail['total_subtotal']
    tenggat_waktu = detail['tanggal_pengembalian']
    denda = hitung_denda(tenggat_waktu)
    total_tagihan = total_subtotal + denda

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

    konfirmasi = input("\nPelanggan sudah membayar total tagihan? (y/t): ").strip().lower()
    if konfirmasi == 'y':
        print("\nMemproses penyelesaian transaksi...")

        ids_alat = [alat['id_alatFK'] for alat in detail['alat_list']]

        sukses, error = selesaikan_pengembalian(
            detail['id_transaksi'], denda, total_tagihan, ids_alat
        )

        if error:
            print(f"❌ Terjadi kesalahan: {error}")
        else:
            print("✅ Transaksi berhasil diselesaikan! Status alat kembali 'Tersedia'.")

        input("\nTekan Enter untuk kembali...")
    else:
        print("\n⚠️  Proses pengembalian dibatalkan.")
        input("Tekan Enter untuk kembali...")

# ================ Laporan ================

def menu_laporan():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 22 + "MENU LAPORAN")
        print("=" * 60)
        print("\n  [1] Transaksi Belum Dibayar")
        print("  [2] Transaksi Sudah Lunas")
        print("  [3] Pendapatan Hari Ini")
        print("  [4] Alat Paling Sering Disewa")
        print("  [0] Kembali")
        print("=" * 60)

        pilihan = input("\nPilih [0-4]: ").strip()

        if pilihan == "1":
            laporan_belum_dibayar()
        elif pilihan == "2":
            laporan_sudah_lunas()
        elif pilihan == "3":
            laporan_pendapatan_harian()
        elif pilihan == "4":
            laporan_alat_tersewa()
        elif pilihan == "0":
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")

def laporan_belum_dibayar():
    clear_screen()
    print("=" * 75)
    print(" " * 22 + "TRANSAKSI BELUM DIBAYAR")
    print("=" * 75)

    hasil = transaksi_belum_dibayar()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    if not hasil:
        print("\n  Tidak ada transaksi yang belum dibayar.")
        input("\nTekan Enter untuk kembali...")
        return

    print(tabulate(hasil,
                   headers=["ID", "Pelanggan", "Tgl Sewa", "Tgl Kembali",
                             "Nama Alat", "Subtotal"],
                   tablefmt="simple", maxcolwidths=20))
    print(f"\n  Total: {len(hasil)} transaksi belum dibayar")
    input("\nTekan Enter untuk kembali...")

def laporan_sudah_lunas():
    clear_screen()
    print("=" * 75)
    print(" " * 22 + "TRANSAKSI SUDAH LUNAS")
    print("=" * 75)

    hasil = transaksi_sudah_dibayar()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    if not hasil:
        print("\n  Belum ada transaksi yang lunas.")
        input("\nTekan Enter untuk kembali...")
        return

    print(tabulate(hasil,
                   headers=["ID", "Pelanggan", "Tgl Sewa", "Tgl Kembali",
                             "Nama Alat", "Subtotal"],
                   tablefmt="simple", maxcolwidths=20))
    print(f"\n  Total: {len(hasil)} transaksi lunas")
    input("\nTekan Enter untuk kembali...")

def laporan_pendapatan_harian():
    clear_screen()
    print("=" * 60)
    print(" " * 20 + "PENDAPATAN HARI INI")
    print("=" * 60)

    hasil = total_pendapatan_harian()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return

    tanggal, jumlah_trx, total = hasil
    total = total or 0  

    print(f"\n  Tanggal          : {tanggal}")
    print(f"  Jumlah Transaksi : {jumlah_trx or 0} transaksi")
    print(f"  Total Pendapatan : Rp {total:,}")
    input("\nTekan Enter untuk kembali...")

def laporan_alat_tersewa():
    clear_screen()
    print("=" * 65)
    print(" " * 18 + "ALAT PALING SERING DISEWA")
    print("=" * 65)

    hasil = alat_paling_sering_disewa()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
        return
    if not hasil:
        print("\n  Belum ada data penyewaan.")
        input("\nTekan Enter untuk kembali...")
        return

    print(tabulate(hasil,
                   headers=["Nama Alat", "Jenis", "Total Disewa", "Total Pendapatan"],
                   tablefmt="simple", maxcolwidths=25))
    input("\nTekan Enter untuk kembali...")