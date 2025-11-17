
totharga = 0

def tampilan():
    print("\t\t                                          ==================================")
    print("\t\t                                                   APOTEK SEMPURNA")
    print("\t\t                                          ==================================")
    print()
    print()
    print()

def menu():
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\t\t                                    >>>>>SILAHKAN PILIH OBAT YANG TERSEDIA<<<<<")
    print()
    print(" \t1. ACLONAC JEL\t\t : Rp 5.000,00\n \t2. ACNOL LOTION\t\t : Rp 4.500,00\n \t3. ACTIFED SIRUP 120 ML  : Rp 8.000,00\n \t4. ACTIFED SIRUP 60 ML\t : Rp 4.000,00\n \t5. ADALAT 10 MG TABLET\t : Rp 10.000,00\n \t6. ADALAT 5 MG TABLET\t : Rp 5.000,00\n \t7. ADALAT OROS 20 MG\t : Rp 12.000,00\n \t8. ADALAT OROS 30 MG\t : Rp 15.000,00\n \t9. ADONA AMPUL 10 ML\t : Rp 10.000,00\n \t10. ADONA AMPUL 50 ML\t : Rp 50.000,00")
    print()
    print("\t\t                                               >>>DISKON TERSEDIA<<< ")
    print()
    print(" \t1. DISKON 5% JIKA PEMBELIAN MENCAPAI Rp 25.000,00\n \t2. DISKON 10% JIKA PEMBELIAN MENCAPAI Rp 50.000,00\n \t3. DISKON 15% JIKA PEMBELIAN MENCAPAI Rp 100.000,00")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

def login():
    print("SILAHKAN LOGIN")
    Nama = input("Masukkan Nama Pengguna : ").upper()
    PW = input("Masukkan Password Pengguna : ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"Nama Pengguna\t  : {Nama}")
    print(f"Password Pengguna : {PW}")
    print()
    print()
    print()
    print()
    print()
    print()
    print()
    print()
    print()
    print()
    print(f"\t\t                                          SELAMAT '{Nama}' ANDA BERHASIL LOGIN")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

def totalbeli():
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"TOTAL PEMBELIAN ANDA ADALAH {totharga}")
    if totharga >= 25000 :
        print("Selamat anda mendapatkan diskon 5%")
        after = totharga - totharga*5/100
        print(f"Total harga setelah diberi diskon adalah {after}")
    elif totharga >= 50000 :
        print("Selamat anda mendapatkan diskon 10%")
        after = totharga - totharga*10/100
        print(f"Total harga setelah diberi diskon adalah {after}")
    elif totharga >= 100000 :
        print("Selamat anda mendapatkan diskon 15%")
        after = totharga - totharga*15/100
        print(f"Total harga setelah diberi diskon adalah {after}")

    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


tampilan()
login()
menu()

while True:
    beli = int(input("PILIH OBAT YANG INGIN DI BELI 1-10 (PILIH 0 UNTUK BERHENTI MEMESAN): "))
    if beli == 1 :
        m1 = " ACLONAC JEL "
        harga1 = 5000
        totharga += harga1
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 2 :
        m2 = " ACNOL LOTION "
        harga2 = 4500
        totharga += harga2
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 3 :
        m3 = " ACTIFED SIRUP 120ML "
        harga3 = 8000
        totharga += harga3
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 4 :
        m4 = " ACTIFED SIRUP 60ML "
        harga4 = 4000
        totharga += harga4
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 5 : 
        m5 = " ADALAT 10 MG TABLET "
        harga5 = 10000
        totharga += harga5
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 6 :
        m6 = " ADALAT 5 MG TABLET "
        harga6 = 5000
        totharga += harga6
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 7 :
        m7 = " ADALAT OROS 20 MG "
        harga7 = 12000
        totharga += harga7
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 8 :
        m8 = " ADALAT OROS 30 MG "
        harga8 = 15000
        totharga += harga8
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 9 :
        m9 = " ADONA AMPUL 10ML "
        harga9 = 10000
        totharga += harga9
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    elif beli == 10 :
        m10 = " ADONA AMPUL 50ML "
        harga10 = 50000
        totharga += harga10
        print("PESANAN BERHASIL DITAMBAHKAN ><")
        print()

    else:
        break

totalbeli()