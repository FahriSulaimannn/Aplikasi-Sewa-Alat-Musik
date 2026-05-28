import os
from pelanggan import *

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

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
            sewa_baru_menu()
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
            tampilkan_semua_pelanggan()
        elif pilihan == '2':
            cari_pelanggan_menu()
        elif pilihan == '3':
            tambah_pelanggan()
        elif pilihan == '4':
            edit_pelanggan_menu()
        elif pilihan == '5':
            hapus_pelanggan_menu()
        elif pilihan == '0':
            break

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

main_menu()