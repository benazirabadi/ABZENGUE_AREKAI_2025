import os
import json
from datetime import datetime

# File untuk menyimpan data absensi
DATA_FILE = "absensi_siswa.json"

# Password admin
ADMIN_PASSWORD = "123"

# Fungsi untuk memuat data absensi dari file
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {}

# Fungsi untuk menyimpan data absensi ke file
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

# Fungsi untuk menampilkan menu utama dengan tampilan menarik
def display_main_menu():
    print("\n" + "="*60)
    print("              APLIKASI ABSENSI SISWA")
    print("              SMK Negeri 1 Dlanggu")
    print("="*60)
    print("1. Absen Siswa (Masukkan Nama, NISN, Kelas, Jurusan)")
    print("2. Lihat Daftar Absensi")
    print("3. Menu Admin (Hapus Data)")
    print("4. Keluar")
    print("="*60)

# Fungsi untuk absen siswa
def absen_siswa(data):
    nama = input("Masukkan Nama Anda: ").strip()
    if not nama:
        print("Nama tidak boleh kosong!")
        return
    nisn = input("Masukkan NISN Anda: ").strip()
    if not nisn:
        print("NISN tidak boleh kosong!")
        return
    kelas = input("Masukkan Nama Kelas Anda: ").strip()
    if not kelas:
        print("Nama Kelas tidak boleh kosong!")
        return
    jurusan = input("Masukkan Jurusan Anda: ").strip()
    if not jurusan:
        print("Jurusan tidak boleh kosong!")
        return
    
    waktu_absen = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    absensi_baru = {
        "nama": nama,
        "kelas": kelas,
        "jurusan": jurusan,
        "waktu": waktu_absen
    }
    
    if nisn not in data:
        data[nisn] = []
    data[nisn].append(absensi_baru)
    save_data(data)
    print(f"Absen berhasil! Nama: {nama}, NISN: {nisn}, Kelas: {kelas}, Jurusan: {jurusan}, Waktu: {waktu_absen}")

# Fungsi untuk melihat daftar absensi
def lihat_absensi(data):
    print("\n" + "="*90)
    print("                              DAFTAR ABSENSI SISWA")
    print("="*90)
    print(f"{'NISN':<15} {'Nama':<20} {'Kelas':<15} {'Jurusan':<15} {'Waktu Absen':<20}")
    print("-"*90)
    if not data:
        print("Belum ada siswa yang absen.")
    else:
        for nisn, absensi_list in data.items():
            for absensi in absensi_list:
                print(f"{nisn:<15} {absensi['nama']:<20} {absensi['kelas']:<15} {absensi['jurusan']:<15} {absensi['waktu']:<20}")
    print("="*90)

# Fungsi untuk menu admin
def menu_admin(data):
    password = input("Masukkan password admin: ").strip()
    if password != ADMIN_PASSWORD:
        print("Password salah! Akses ditolak.")
        return
    
    print("\n" + "="*50)
    print("         MENU ADMIN")
    print("="*50)
    print("1. Hapus Absensi Berdasarkan NISN, Tanggal, dan Waktu")
    print("2. Reset Semua Absensi")
    print("3. Kembali ke Menu Utama")
    print("="*50)
    
    choice = input("Pilih opsi: ").strip()
    if choice == "1":
        nisn = input("Masukkan NISN: ").strip()
        tanggal = input("Masukkan Tanggal (format: YYYY-MM-DD): ").strip()
        waktu = input("Masukkan Waktu (format: HH:MM:SS): ").strip()
        waktu_absen = f"{tanggal} {waktu}"
        
        if nisn in data:
            found = False
            for i, absensi in enumerate(data[nisn]):
                if absensi['waktu'] == waktu_absen:
                    print("\nData absensi yang akan dihapus:")
                    print(f"NISN: {nisn}")
                    print(f"Nama: {absensi['nama']}")
                    print(f"Kelas: {absensi['kelas']}")
                    print(f"Jurusan: {absensi['jurusan']}")
                    print(f"Waktu Absen: {absensi['waktu']}")
                    confirm = input("Apakah Anda yakin ingin menghapus data ini? (y/n): ").strip().lower()
                    if confirm == "y":
                        del data[nisn][i]
                        if not data[nisn]:
                            del data[nisn]
                        save_data(data)
                        print("Absensi berhasil dihapus.")
                        found = True
                        break
            if not found:
                print("Absensi dengan NISN, tanggal, dan waktu tersebut tidak ditemukan.")
        else:
            print("NISN tidak ditemukan.")
    elif choice == "2":
        confirm = input("Apakah Anda yakin ingin reset semua absensi? (y/n): ").strip().lower()
        if confirm == "y":
            data.clear()
            save_data(data)
            print("Semua absensi berhasil direset.")
        else:
            print("Reset dibatalkan.")
    elif choice == "3":
        return
    else:
        print("Pilihan tidak valid.")

# Fungsi utama
def main():
    data = load_data()
    while True:
        display_main_menu()
        choice = input("Pilih opsi: ").strip()
        if choice == "1":
            absen_siswa(data)
        elif choice == "2":
            lihat_absensi(data)
        elif choice == "3":
            menu_admin(data)
        elif choice == "4":
            print("Terima kasih telah menggunakan aplikasi absensi!")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
        input("\nTekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    main()
