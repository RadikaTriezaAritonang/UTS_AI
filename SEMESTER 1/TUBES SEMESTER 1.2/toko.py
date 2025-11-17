totharga = 0
orders = []
nota = 'notaapotek.txt'


print("\t\t                                          ==================================")
print("\t\t                                                   APOTEK SEMPURNA")
print("\t\t                                          ==================================")
print("\n\n")


def menu():
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\t\t                                    >>>>>SILAHKAN PILIH OBAT YANG TERSEDIA<<<<<")
    print()
    print(" \t1. ACLONAC JEL\t\t : Rp 5.000,00\n \t2. ACNOL LOTION\t\t : Rp 4.500,00\n \t3. ACTIFED SIRUP 120 ML  : Rp 8.000,00\n \t4. ACTIFED SIRUP 60 ML\t : Rp 4.000,00\n \t5. ADALAT 10 MG TABLET\t : Rp 10.000,00\n \t6. ADALAT 5 MG TABLET\t : Rp 5.000,00\n \t7. ADALAT OROS 20 MG\t : Rp 12.000,00\n \t8. ADALAT OROS 30 MG\t : Rp 15.000,00\n \t9. ADONA AMPUL 10 ML\t : Rp 10.000,00\n \t10. ADONA AMPUL 50 ML\t : Rp 50.000,00")
    print("\n")
    print("\t\t                                               >>>DISKON TERSEDIA<<< ")
    print("\n")
    print(" \t1. DISKON 5% JIKA PEMBELIAN MENCAPAI Rp 25.000,00\n \t2. DISKON 10% JIKA PEMBELIAN MENCAPAI Rp 50.000,00\n \t3. DISKON 15% JIKA PEMBELIAN MENCAPAI Rp 100.000,00")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


def login():
    print("SILAHKAN LOGIN")
    Nama = input("Masukkan Nama Pengguna : ").upper()
    PW = input("Masukkan Password Pengguna : ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"Nama Pengguna\t  : {Nama}")
    print(f"Password Pengguna : {PW}")
    print(f"\t\t                                          SELAMAT '{Nama}' ANDA BERHASIL LOGIN")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


def totalbeli():
    global totharga
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"TOTAL PEMBELIAN ANDA ADALAH Rp {totharga}")
    if totharga >= 100000 :
        print("Selamat anda mendapatkan diskon 15%")
        after = totharga - totharga*15/100
    elif totharga >= 50000 :
        print("Selamat anda mendapatkan diskon 10%")
        after = totharga - totharga*10/100    
    elif totharga >= 25000 :
        print("Selamat anda mendapatkan diskon 5%")
        after = totharga - totharga*5/100
    else : 
        print("Pesanan tidak mencukupi syarat untuk mendapat diskon")
        after = totharga

    print(f"Total harga setelah diberi diskon adalah Rp {after}")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


def penampilan():
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    if len(orders) == 0:
        print("Tidak ada pesanan.")
    else:
        print("Daftar Pesanan :")
        for nomor , nama in enumerate(orders, 1):
            print(f"{nomor}. {nama[0]} - Rp {nama[1]}")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


def tambah():
    global totharga
    menu = [
        [1, "ACLONAC JEL", 5000],
        [2, "ACNOL LOTION", 4500],
        [3, "ACTIFED SIRUP 120ML", 8000],
        [4, "ACTIFED SIRUP 60ML", 4000],
        [5, "ADALAT 10 MG TABLET", 10000],
        [6, "ADALAT 5 MG TABLET", 5000],
        [7, "ADALAT OROS 20 MG", 12000],
        [8, "ADALAT OROS 30 MG", 15000],
        [9, "ADONA AMPUL 10ML", 10000],
        [10, "ADONA AMPUL 50ML", 50000]
    ]
    pilihan = input("Pilih obat yang ingin dibeli (1-10) : ")
    
    if pilihan.isdigit():
        pilihan = int(pilihan)
        if 1 <= pilihan <= 10:
            nama, harga = menu[pilihan - 1][1], menu[pilihan - 1][2]
            orders.append((nama, harga))
            totharga += harga
            print(f"{nama} berhasil ditambahkan.")
        else:
            print("Pilihan tidak valid. Masukkan angka antara 1 sampai 10.")
    else:
        print("Masukkan angka yang valid.")


def perbarui():
    global totharga
    penampilan()
    
    baru = input("Masukkan nomor pesanan yang ingin diperbarui: ")
    
    if baru.isdigit():
        baru = int(baru) - 1  
        if 0 <= baru < len(orders):
            print(f"Pesanan sebelumnya: {orders[baru]}")
            terbaru = input("Pilih obat baru (1-10): ")
            
            if terbaru.isdigit():
                terbaru = int(terbaru)
                menu = [
                    [1, "ACLONAC JEL", 5000],
                    [2, "ACNOL LOTION", 4500],
                    [3, "ACTIFED SIRUP 120ML", 8000],
                    [4, "ACTIFED SIRUP 60ML", 4000],
                    [5, "ADALAT 10 MG TABLET", 10000],
                    [6, "ADALAT 5 MG TABLET", 5000],
                    [7, "ADALAT OROS 20 MG", 12000],
                    [8, "ADALAT OROS 30 MG", 15000],
                    [9, "ADONA AMPUL 10ML", 10000],
                    [10, "ADONA AMPUL 50ML", 50000]
                ]
                if 1 <= terbaru <= 10:
                    namabaru, hargabaru = menu[terbaru - 1][1], menu[terbaru - 1][2]
                    harga_lama = orders[baru][1]
                    totharga -= harga_lama 
                    orders[baru] = (namabaru, hargabaru)
                    totharga += hargabaru
                    print(f"Pesanan berhasil diperbarui menjadi {namabaru}.")
                else:
                    print("Pilihan obat baru tidak valid.")
            else:
                print("Masukkan angka yang valid untuk obat baru.")
        else:
            print("Nomor pesanan tidak valid.")
    else:
        print("Masukkan nomor pesanan yang valid.")


def penghapus():
    global totharga
    penampilan()
    hapus = input("Masukkan nomor pesanan yang ingin dihapus : ")
    if hapus.isdigit():
        hapus = int(hapus) - 1
        if 0 <= hapus < len(orders):
            nama, harga = orders.pop(hapus)
            totharga -= harga
            print(f"Pesanan {nama} berhasil dihapus.")
        else:
            print("Nomor pesanan tidak valid.")
    else:
        print("Masukkan nomor pesanan yang valid.")


def simpan_nota():
    global totharga
    with open(nota, 'w') as file:
        file.write("\t\t                                          ==================================\n")
        file.write("\t\t                                                   APOTEK SEMPURNA\n")
        file.write("\t\t                                          ==================================\n\n")
        
        file.write("Daftar Pesanan:\n")
        for nomor, (nama, harga) in enumerate(orders, 1):
            file.write(f"{nomor}. {nama} - Rp {harga}\n")
        
        file.write("\nTotal Pembelian: Rp " + str(totharga) + "\n")
        if totharga >= 100000:
            diskon = 15
        elif totharga >= 50000:
            diskon = 10
        elif totharga >= 25000:
            diskon = 5
        else:
            diskon = 0
        
        after = totharga - (totharga * diskon / 100)
        file.write(f"Diskon: {diskon}%\n")
        file.write(f"Total Setelah Diskon: Rp {after}\n")


login()
menu()

while True:
    print("\n1. Tambah Pesanan\n2. Lihat Pesanan\n3. Update Pesanan\n4. Hapus Pesanan\n5. Lihat Total Pembelian\n6. Simpan Nota\n0. Keluar")
    pilihan = input("Pilih opsi: ")
    if pilihan == '1':
        tambah()
    elif pilihan == '2':
        penampilan()
    elif pilihan == '3':
        perbarui()
    elif pilihan == '4':
        penghapus()
    elif pilihan == '5':
        totalbeli()
    elif pilihan == '6':
        simpan_nota()
        print("Nota telah disimpan dalam file notaapotek.txt.")
    elif pilihan == '0':
        break
    else:
        print("Pilihan tidak valid.")


