from UI.clear_screen import clear_screen
from UI.pelanggan_ui import menu_kelola_pelanggan
from UI.alat_musik_ui import menu_kelola_alat
from UI.peminjaman_ui import *
from UI.laporan_ui import menu_laporan
from UI.pengembalian_ui import menu_pengembalian
from Fungsi.pelanggan import *

def main_menu():
    while True:
        clear_screen()
        print("=" * 60)
        print(" " * 15 + "SISTEM RENTAL ALAT MUSIK")
        print("=" * 60)
        print()
        print("  [1] 🚀 TRANSAKSI CEPAT")
        print("      1.1 Sewa Alat Musik")
        print("      1.2 Tampilkan Transaksi")
        print("      1.3 Batalkan Transaksi")
        print("      1.4 Pengembalian Alat Musik")
        print()
        print("  [2] 📋 MASTER DATA")
        print("      2.1 Kelola Pelanggan")
        print("      2.2 Kelola Alat Musik")
        print()
        print("  [3] 📊 LAPORAN & INFORMASI")
        print("      3.1 Transaksi Belum Dibayar")
        print("      3.2 Transaksi Sudah Lunas")
        print("      3.3 Laporan Pendapatan Harian")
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
        print("  [1] SEWA ALAT MUSIK")
        print("  [2] TAMPILKAN TRANSAKSI")
        print("  [3] BATALKAN TRANSAKSI")
        print("  [4] PENGEMBALIAN ALAT MUSIK")
        print("  [0] Kembali")
        print("=" * 60)
        
        pilihan = input("\n👉 Pilih menu [0-4]: ").strip()
        
        if pilihan == "1":
            buat_transaksi_menu()
        elif pilihan == "2":
            tampil_transaksi_menu()
        elif pilihan == "3":
            batalkan_transaksi_menu()
        elif pilihan == "4":
            menu_pengembalian()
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