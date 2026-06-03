from datetime import date
from UI.clear_screen import clear_screen
from Fungsi.peminjaman import *
from tabulate import tabulate
from Fungsi.alat_musik import cari_alat_tersedia, ubah_status
from Fungsi.pelanggan import cari_pelanggan, tambah_pelanggan

HEADER_ALAT = ["ID", "Nama Alat", "Jenis", "Harga Sewa/Hari", "Status"]


def _tampilkan_tabel_alat(hasil):
    data_display = []
    for baris in hasil:
        baris = list(baris)
        baris[-1] = "Tersedia" if baris[-1] else "Tidak Tersedia"
        data_display.append(baris)
    print(tabulate(data_display, headers=HEADER_ALAT,
                   tablefmt="simple", maxcolwidths=25))

def peminjaman():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 20 + "MENU TRANSAKSI")
        print("=" * 60)
        print("\n  [1] Buat Transaksi Baru")
        print("  [2] Tampilkan Semua Transaksi")
        print("  [3] Batalkan Transaksi")
        print("  [0] Kembali")
        print("=" * 60)

        pilihan = input("\nPilih [0-3]: ").strip()

        if pilihan == "1":
            buat_transaksi_menu()
        elif pilihan == "2":
            tampil_transaksi_menu()
        elif pilihan == "3":
            batalkan_transaksi_menu()
        elif pilihan == "0":
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")


# ══════════════════════════════════════════════════════════
# FUNGSI UTAMA — semua data dikumpulkan dulu ke variabel,
# database hanya disentuh SETELAH konfirmasi Y
# ══════════════════════════════════════════════════════════
def buat_transaksi_menu():
    clear_screen()
    print("=" * 60)
    print(" " * 20 + "BUAT TRANSAKSI BARU")
    print("=" * 60)

    # ──────────────────────────────────────────────────────
    # TAHAP 1: KUMPULKAN DATA PELANGGAN
    # Belum ada yang disimpan ke database di sini
    # ──────────────────────────────────────────────────────
    print("\n── STEP 1: DATA PELANGGAN ──")
    nama = input("Nama pelanggan: ").strip()
    if not nama:
        input("\n❌ Nama tidak boleh kosong! Tekan Enter...")
        return

    hasil_cari = cari_pelanggan(nama)

    # Variabel penampung data pelanggan (belum disimpan)
    id_pelanggan    = None   # diisi jika pelanggan sudah ada di DB
    pelanggan_baru  = None   # diisi jika pelanggan baru (belum di DB)

    if hasil_cari:
        print("\nPelanggan ditemukan:")
        print(tabulate(hasil_cari,
                       headers=["ID", "Nama", "Alamat", "Telepon", "Email"],
                       tablefmt="simple", maxcolwidths=25))
        pilih = input("\nGunakan pelanggan ini? (y/t): ").strip().lower()

        if pilih == "y":
            # Pelanggan sudah ada → hanya simpan ID-nya
            id_pelanggan = hasil_cari[0][0]
        else:
            # Tolak pelanggan yang ditemukan → input data baru
            # Tapi BELUM disimpan ke DB, hanya ke dict
            pelanggan_baru = _input_data_pelanggan_baru(nama)
            if pelanggan_baru is None:
                return
    else:
        print(f"\n  Pelanggan '{nama}' belum terdaftar.")
        pelanggan_baru = _input_data_pelanggan_baru(nama)
        if pelanggan_baru is None:
            return

    # ──────────────────────────────────────────────────────
    # TAHAP 2: KUMPULKAN PILIHAN ALAT MUSIK
    # Belum ada perubahan status alat di sini
    # ──────────────────────────────────────────────────────
    print("\n── STEP 2: PILIH ALAT MUSIK ──")
    alat_tersedia = cari_alat_tersedia()

    if not alat_tersedia:
        input("\n❌ Tidak ada alat yang tersedia! Tekan Enter...")
        return

    print("\nAlat musik yang tersedia:\n")
    _tampilkan_tabel_alat(alat_tersedia)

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

    # ──────────────────────────────────────────────────────
    # TAHAP 3: KUMPULKAN TANGGAL SEWA
    # ──────────────────────────────────────────────────────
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

    # ──────────────────────────────────────────────────────
    # TAHAP 4: HITUNG SUBTOTAL SEMUA ALAT
    # Semua kalkulasi dilakukan di Python, belum ke DB
    # ──────────────────────────────────────────────────────
    alat_map     = {baris[0]: baris for baris in alat_tersedia}
    detail_list  = []   # tampungan semua data detail transaksi
    ringkasan    = []   # untuk ditampilkan di tabel konfirmasi
    total_harga  = 0

    for id_alat in id_alat_dipilih:
        alat          = alat_map[id_alat]
        nama_alat     = alat[1]
        harga_perhari = alat[3]
        subtotal      = harga_perhari * durasi
        total_harga  += subtotal

        # Simpan ke list (di memori Python, bukan database)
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

    # ──────────────────────────────────────────────────────
    # TAHAP 5: TAMPILKAN RINGKASAN LENGKAP UNTUK KONFIRMASI
    # ──────────────────────────────────────────────────────
    clear_screen()
    print("=" * 60)
    print(" " * 18 + "KONFIRMASI TRANSAKSI")
    print("=" * 60)

    # Info pelanggan
    if id_pelanggan:
        # Pelanggan lama → tampilkan nama dari hasil pencarian
        nama_tampil = hasil_cari[0][1]
        print(f"\n  Pelanggan  : {nama_tampil} (ID: {id_pelanggan})")
    else:
        # Pelanggan baru → tampilkan dari dict pelanggan_baru
        print(f"\n  Pelanggan  : {pelanggan_baru['nama']} (BARU - belum terdaftar)")

    print(f"  Tgl Sewa   : {tgl_sewa}")
    print(f"  Tgl Kembali: {tgl_kembali}")
    print(f"  Durasi     : {durasi} hari")
    print()

    # Tabel alat
    print(tabulate(ringkasan,
                   headers=["ID Alat", "Nama Alat", "Harga/Hari", "Durasi", "Subtotal"],
                   tablefmt="simple"))
    print("-" * 60)
    print(f"  {'TOTAL ESTIMASI':50} Rp {total_harga:,}")
    print("-" * 60)
    print("\n  ⚠️  Pembayaran final dilakukan saat pengembalian.")
    print("  ⚠️  Denda Rp 10.000/hari jika terlambat.")

    # ──────────────────────────────────────────────────────
    # TAHAP 6: KONFIRMASI — baru di sini database disentuh
    # Jika batal → tidak ada satupun yang tersimpan
    # ──────────────────────────────────────────────────────
    print()
    konfirmasi = input("Konfirmasi dan simpan transaksi? (y/t): ").strip().lower()

    if konfirmasi != "y":
        # ← Tidak ada yang perlu di-rollback karena belum ada yang tersimpan
        print("\n⚠️  Transaksi dibatalkan. Tidak ada data yang tersimpan.")
        input("\nTekan Enter untuk kembali...")
        return

    # ── Mulai simpan ke database ───────────────────────
    print("\nMenyimpan data...")

    # 1. Simpan pelanggan baru jika perlu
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

    # 2. Simpan header transaksi
    id_transaksi = tambah_transaksi(id_pelanggan, tgl_sewa, tgl_kembali)
    if id_transaksi is None:
        input("\n❌ Gagal menyimpan transaksi! Tekan Enter...")
        return
    print(f"  ✅ Transaksi dibuat (ID: {id_transaksi})")

    # 3. Simpan detail per alat + ubah status alat
    for item in detail_list:
        tambah_detail_transaksi(
            id_transaksi,
            item['id_alat'],
            item['harga'],
            item['durasi'],
            item['subtotal']
        )
        ubah_status(item['id_alat'], False)
        print(f"  ✅ {item['nama_alat']} → status: Tidak Tersedia")

    # 4. Update total biaya ke header transaksi
    update_total_transaksi(id_transaksi, total_harga)

    # ── Selesai ────────────────────────────────────────
    print()
    print("=" * 60)
    print(f"  🎉 TRANSAKSI BERHASIL DISIMPAN!")
    print(f"     ID Transaksi : {id_transaksi}")
    print(f"     Total        : Rp {total_harga:,}")
    print("=" * 60)
    input("\nTekan Enter untuk kembali...")


# ══════════════════════════════════════════════════════════
# HELPER — Kumpulkan data pelanggan baru ke dict (bukan DB)
# Return: dict data pelanggan, atau None jika batal
# ══════════════════════════════════════════════════════════
def _input_data_pelanggan_baru(nama):
    print("\n  Lengkapi data pelanggan baru:")
    alamat     = input("  Alamat    : ").strip()
    no_telepon = input("  Telepon   : ").strip()
    email      = input("  Email     : ").strip()

    if not all([alamat, no_telepon, email]):
        input("\n❌ Semua field wajib diisi! Tekan Enter...")
        return None

    # Return DICT — belum INSERT ke database sama sekali
    return {
        'nama'      : nama,
        'alamat'    : alamat,
        'no_telepon': no_telepon,
        'email'     : email
    }


# ─────────────────────────────────────────
def tampil_transaksi_menu():
    clear_screen()
    print("\n" + "=" * 60)
    print(" " * 18 + "DAFTAR SEMUA TRANSAKSI")
    print("=" * 60)

    hasil = tampil_transaksi()

    if hasil is None:
        input("\n❌ Gagal terhubung ke database! Tekan Enter...")
    elif not hasil:
        print("\n  Belum ada transaksi.")
        input("\nTekan Enter untuk kembali...")
    else:
        header = ["ID", "ID Pelanggan", "Tgl Sewa", "Tgl Kembali", "Denda", "Total"]
        print(tabulate(hasil, headers=header, tablefmt="simple"))
        input("\nTekan Enter untuk kembali...")


# ─────────────────────────────────────────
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

        id_alat_list = get_id_alat_by_transaksi(id_transaksi)
        if id_alat_list:
            for (id_alat,) in id_alat_list:
                ubah_status(id_alat, True)

        jumlah = batalkan_transaksi(id_transaksi)

        if jumlah is None:
            print("\n❌ Gagal terhubung ke database!")
        elif jumlah == 0:
            print(f"\n❌ Transaksi ID '{id_transaksi}' tidak ditemukan!")
        else:
            print(f"\n✅ Transaksi ID {id_transaksi} berhasil dibatalkan.")

        lanjut = input("\nBatalkan transaksi lain? (y/t): ").strip().lower()
        if lanjut != "y":
            break