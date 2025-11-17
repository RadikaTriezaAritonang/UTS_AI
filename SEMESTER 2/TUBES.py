import hashlib

# Node untuk Linked List
class PenggunaNode:
    def __init__(self, nama, email):
        self.nama = nama
        self.email = email
        self.berikutnya = None

class DaftarPengguna:
    def __init__(self):
        self.awal = None

    def tambah_pengguna(self, nama, email):
        pengguna_baru = PenggunaNode(nama, email)
        pengguna_baru.berikutnya = self.awal
        self.awal = pengguna_baru

    def cari_pengguna(self, email):
        saat_ini = self.awal
        while saat_ini:
            if saat_ini.email == email:
                return saat_ini
            saat_ini = saat_ini.berikutnya
        return None

# Sistem Reservasi
class SistemReservasi:
    def __init__(self):
        self.tempat = {}  # Dictionary tempat
        self.reservasi = {}  # Hash Table
        self.antrian_tunggu = []  # Queue
        self.tumpukan_batal = []  # Stack
        self.pengguna = DaftarPengguna()

    def buat_kunci_hash(self, email, id_tempat):
        return hashlib.sha256(f"{email}-{id_tempat}".encode()).hexdigest()

    def tambah_tempat(self, id_tempat, nama_tempat, kapasitas):
        self.tempat[id_tempat] = {
            'nama': nama_tempat,
            'kapasitas': kapasitas,
            'terisi': 0
        }

    def daftar_pengguna(self, nama, email):
        if not self.pengguna.cari_pengguna(email):
            self.pengguna.tambah_pengguna(nama, email)
            print(f"✅ Pengguna {nama} berhasil didaftarkan.")
        else:
            print(f"⚠️ Pengguna dengan email {email} sudah terdaftar.")

    def pesan_tempat(self, email, id_tempat):
        pengguna = self.pengguna.cari_pengguna(email)
        if not pengguna:
            print("❌ Pengguna belum terdaftar.")
            return

        if id_tempat not in self.tempat:
            print("❌ Tempat tidak ditemukan.")
            return

        tempat = self.tempat[id_tempat]
        kunci = self.buat_kunci_hash(email, id_tempat)

        if tempat['terisi'] < tempat['kapasitas']:
            tempat['terisi'] += 1
            self.reservasi[kunci] = {'pengguna': email, 'tempat': id_tempat}
            print(f"✅ Reservasi berhasil untuk {email} di {tempat['nama']}")
        else:
            self.antrian_tunggu.append((email, id_tempat))
            print(f"ℹ️ Tempat penuh. {email} dimasukkan ke dalam antrian tunggu.")

    def batalkan_reservasi(self, email, id_tempat):
        kunci = self.buat_kunci_hash(email, id_tempat)
        if kunci in self.reservasi:
            del self.reservasi[kunci]
            self.tempat[id_tempat]['terisi'] -= 1
            self.tumpukan_batal.append((email, id_tempat))
            print(f"✅ Reservasi {email} di tempat {id_tempat} dibatalkan.")

            if self.antrian_tunggu:
                email_berikut, tempat_berikut = self.antrian_tunggu.pop(0)
                self.pesan_tempat(email_berikut, tempat_berikut)
        else:
            print("❌ Reservasi tidak ditemukan.")

    def cari_reservasi(self, email):
        hasil = []
        for kunci, data in self.reservasi.items():
            if data['pengguna'] == email:
                hasil.append(data)
        return hasil

    def urutkan_reservasi(self):
        return sorted(self.reservasi.values(), key=lambda x: x['tempat'])

    def tampilkan_tempat(self):
        print("\n📋 Daftar Tempat:")
        for idt, info in self.tempat.items():
            print(f"{idt}: {info['nama']} (Kapasitas: {info['kapasitas']}, Terisi: {info['terisi']})")


# =================== PROGRAM UTAMA ===================

def menu():
    print("""
========= MENU =========
1. Tambah Tempat
2. Daftar Pengguna
3. Pesan Tempat
4. Batalkan Reservasi
5. Lihat Tempat
6. Cari Reservasi
7. Urutkan Reservasi
8. Tumpukan Batal
9. Keluar
========================
""")

sistem = SistemReservasi()

while True:
    menu()
    pilihan = input("Pilih menu (1-9): ")

    if pilihan == "1":
        id_tempat = input("ID Tempat: ")
        nama = input("Nama Tempat: ")
        kapasitas = int(input("Kapasitas: "))
        sistem.tambah_tempat(id_tempat, nama, kapasitas)

    elif pilihan == "2":
        nama = input("Nama Pengguna: ")
        email = input("Email Pengguna: ")
        sistem.daftar_pengguna(nama, email)

    elif pilihan == "3":
        email = input("Email Pengguna: ")
        id_tempat = input("ID Tempat: ")
        sistem.pesan_tempat(email, id_tempat)

    elif pilihan == "4":
        email = input("Email Pengguna: ")
        id_tempat = input("ID Tempat: ")
        sistem.batalkan_reservasi(email, id_tempat)

    elif pilihan == "5":
        sistem.tampilkan_tempat()

    elif pilihan == "6":
        email = input("Email Pengguna: ")
        hasil = sistem.cari_reservasi(email)
        print("🔍 Hasil Pencarian:")
        if hasil:
            for data in hasil:
                print(data)
        else:
            print("Tidak ada reservasi ditemukan.")

    elif pilihan == "7":
        print("📊 Reservasi Diurutkan Berdasarkan ID Tempat:")
        data = sistem.urutkan_reservasi()
        for r in data:
            print(r)

    elif pilihan == "8":
     if sistem.tumpukan_batal:
        print("📦 Tumpukan Pembatalan (terakhir dibatalkan ditampilkan dulu):")
        for email, id_tempat in reversed(sistem.tumpukan_batal):
            print(f"- {email} membatalkan tempat {id_tempat}")
     else:
            print("📭 Belum ada pembatalan.")

    elif pilihan == "9":
        print("👋 Terima kasih. Program berakhir.")
        break

    else:
        print("❌ Pilihan tidak valid. Coba lagi.")
