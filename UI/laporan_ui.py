from tabulate import tabulate
from UI.clear_screen import clear_screen
from Fungsi.laporan import *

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


# ─────────────────────────────────────────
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


# ─────────────────────────────────────────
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


# ─────────────────────────────────────────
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
    total = total or 0  # jika SUM = NULL (tidak ada transaksi), jadikan 0

    print(f"\n  Tanggal          : {tanggal}")
    print(f"  Jumlah Transaksi : {jumlah_trx or 0} transaksi")
    print(f"  Total Pendapatan : Rp {total:,}")
    input("\nTekan Enter untuk kembali...")


# ─────────────────────────────────────────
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