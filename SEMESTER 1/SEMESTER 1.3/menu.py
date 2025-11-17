import index

print("\t\t                                          ==================================")
print("\t\t                                                   APOTEK MAGISTER")
print("\t\t                                          ==================================")
print("\n\n")

def login():
        print("Selamat datang di program kasir apotek, silahkan login ")
        nama = input("Masukkan Nama Pengguna : ").upper()
        while True :
            pw = int(input("Masukkan Password : "))
            if pw == 999 :
                    print(">>>Password yang dimasukkan benar<<<")
                    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    print(f"\t\t                                          SELAMAT '{nama}' ANDA BERHASIL LOGIN")
                    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    return False
            else :
                print("Password yang anda masukkan salah, silahkan masukkan password ulang")

def menu():
    while True:
            print("Silahkan Pilih Opsi yang anda ingin jalankan")
            print("1. Tambah Orderan")
            print("2. Lihat Orderan")
            print("3. Ubah Orderan")
            print("4. Hapus Orderan")
            print("5. Hitung Orderan")
            print("6. Cetak Nota")
            print("7. Keluar")

            pilihan = input("Pilih menu (1-7) : ")
            print()

            if pilihan == "1":
                nama = input("Masukkan Nama Obat : ").upper()
                jumlah = int(input("Masukkan jumlah obat : "))
                harga = int(input("Masukkan harga per sachet : "))
                index.tambah(nama, jumlah, harga)

            elif pilihan == "2":
                index.lihat()

            elif pilihan == "3":
                index.lihat()
                nomor = int(input("Masukkan nomor orderan yang ingin diubah : ")) - 1
                nama = input("Masukkan nama obat baru : ")
                jumlah = int(input("Masukkan jumlah obat baru : "))
                harga = int(input("Masukkan harga per sachet baru : "))
                index.ubah(nomor, nama, jumlah, harga)

            elif pilihan == "4":
                index.lihat()
                nomor = int(input("Masukkan nomor obat yang ingin dihapus : ")) - 1
                index.hapus(nomor)

            elif pilihan == "5":
                index.totalpes()

            elif pilihan == "6":
                index.cetak()

            elif pilihan == "7":
                print("Terima Kasih Sudah Bekerja Sama Dengan Baik")
                break

            else:
                print("Pilihan tidak valid. Silakan coba lagi.\n")


login()
menu()


