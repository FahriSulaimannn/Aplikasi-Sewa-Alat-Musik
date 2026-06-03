from UI.clear_screen import clear_screen
from UI.pelanggan_ui import menu_kelola_pelanggan
from UI.alat_musik_ui import menu_kelola_alat
from UI.peminjaman_ui import peminjaman
from Fungsi.pelanggan import *

def main_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 15 + "SISTEM RENTAL ALAT MUSIK")
        print("=" * 60)
        print()
        print("  [1] 🚀 TRANSAKSI CEPAT")
        print("      1.1 Sewa Baru")
        print("      1.2 Pengembalian")
        print()
        print("  [2] 📋 MASTER DATA")
        print("      2.1 Kelola Pelanggan")
        print("      2.2 Kelola Alat Musik")
        print()
        print("  [3] 📊 LAPORAN & INFORMASI")
        print("      3.1 Transaksi Aktif")
        print("      3.2 Riwayat Transaksi")
        print("      3.3 Laporan Pendapatan")
        print("      3.4 Alat Terpopuler")
        print()
        print("  [0] Keluar")
        print("=" * 60)
        
        pilihan = input("\n👉 Pilih menu [0-3]: ").strip()
        
        if pilihan == "1":
            menu_transaksi()
        elif pilihan == "2":
            menu_master_data()
        elif pilihan == "3":
            menu_laporan()
        elif pilihan == "0":
            print("\n✅ Terima kasih! Aplikasi ditutup.")
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")

def menu_transaksi():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 15 + "MENU TRANSAKSI")
        print("=" * 60)
        print()
        print("  [1] SEWA BARU")
        print("  [2] PENGEMBALIAN")
        print("  [0] Kembali")
        print("=" * 60)
        
        pilihan = input("\n👉 Pilih menu [0-2]: ").strip()
        
        if pilihan == "1":
            peminjaman()
        elif pilihan == "2":
            pengembalian_menu()
        elif pilihan == "0":
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")

def menu_master_data():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 15 + "KELOLA MASTER DATA")
        print("=" * 60)
        print()
        print("  [1] KELOLA PELANGGAN")
        print()
        print("  [2] KELOLA ALAT MUSIK")
        print()
        print("  [0] Kembali")
        print("=" * 60)
        
        pilihan = input("\n👉 Pilih menu [0-2]: ").strip()
        
        if pilihan == "1":
            menu_kelola_pelanggan()
        elif pilihan == "2":
            menu_kelola_alat()
        elif pilihan == "0":
            break
        else:
            input("\n❌ Pilihan tidak valid! Tekan Enter...")

main_menu()