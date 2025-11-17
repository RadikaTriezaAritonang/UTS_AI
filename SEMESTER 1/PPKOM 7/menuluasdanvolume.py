import menghitungluasdanvolume

while True:
    print('----------------------------------------------------------')
    print("Pilihlah opsi operasi")
    print("1. Operasi mencari luas bangun datar\n2. Operasi mencari volume bangun ruang\n3. Keluar")
    menu = int(input('Masukkan opsi fitur : '))
    print('----------------------------------------------------------')
    if menu == 1:
        print("anda memilih opsi mencari luas bangun datar")
        print("pilihlah operasi yang ingin anda jalankan\n 1. Persegi\n 2. Persegi panjang\n 3. Jajar genjang\n 4. Segitiga\n 5. KELUAR")
        pilihan=int(input("pilihlah operasi mencari luas bangun datar berikut"))
        print('----------------------------------------------------------')
        if pilihan == 1:
            print("Anda memilih opsi persegi")
            print("Silahkan masukkan nilai sisi pada persegi")
            s = int(input("masukkan nilai sisi pada persegi"))
            print()
            luas=menghitungluasdanvolume.persegi(s)
            print()
            print(f"luas perseginya adalah {luas}")
        elif pilihan == 2:
            print("Anda memilih opsi persegi panjang")
            print("Silahkan masukkan nilai panjang dan lebar pada persegi panjang")
            p = int(input("masukkan nilai panjang pada persegi panjang"))
            l = int(input("masukkan nilai lebar pada persegi panjang"))
            print()
            luas=menghitungluasdanvolume.persegi_panjang(p,l)
            print()
            print(f"Luas persegi panjang adalah {luas}")
        elif pilihan == 3:
            print("Anda memilih opsi Jajar Genjang")
            print("Silahkan masukkan nilai alas dan tinggi pada jajar genjang")
            a = int(input("masukkan nilai alas pada jajar genjang"))
            t = int(input("masukkan nilai tinggi pada jajar genjang"))
            print()
            luas=menghitungluasdanvolume.jajar_genjang(a,t)
            print()
            print(f"Luas jajar genjang adalah {luas}")
        elif pilihan == 4:
            print("Anda memilih opsi Segitiga")
            print("Silahkan masukkan nilai alas dan tinggi pada Segitiga")
            a = int(input("masukkan nilai alas pada Segitiga"))
            t = int(input("masukkan nilai tinggi pada Segitiga"))
            print()
            luas=menghitungluasdanvolume.segitiga(a,t)
            print()
            print(f"Luas Segitiga adalah {luas}")
        elif pilihan == 5:
            print("Anda memilih untuk keluar dari program")
            break
        else :
            print("Anda keluar dari program")
            break

    if menu == 2:
        print("anda memilih opsi mencari volume bangun ruang")
        print("pilihlah operasi yang ingin anda jalankan\n 1. Kubus\n 2. Balok\n 3. Tabung\n 4. KELUAR")
        pilihan=int(input("pilihlah operasi mencari volume bangun ruang berikut"))
        print('----------------------------------------------------------')
        if pilihan == 1:
            print("Anda memilih opsi Kubus")
            print("Silahkan masukkan nilai sisi Kubus")
            s = int(input("masukkan nilai sisi Kubus"))
            print()
            volume=menghitungluasdanvolume.kubus(s)
            print()
            print(f"volume kubus adalah {volume}")
        elif pilihan == 2:
            print("Anda memilih opsi Balok")
            print("Silahkan masukkan nilai panjang, lebar, dan tinggi pada balok")
            p = int(input("masukkan nilai panjang pada balok"))
            l = int(input("masukkan nilai lebar pada balok"))
            t = int(input("masukkan nilai tinggi pada balok"))
            print()
            volume=menghitungluasdanvolume.balok(p,l,t)
            print()
            print(f"Volume pada balok adalah {volume}")
        elif pilihan == 3:
            print("Anda memilih opsi Tabung")
            print("Silahkan masukkan nilai jari-jari dan tinggi pada tabung")
            r = int(input("masukkan nilai jari-jari pada tabung"))
            t = int(input("masukkan nilai tinggi pada tabung"))
            print()
            volume=menghitungluasdanvolume.tabung(r,t)
            print()
            print(f"Luas jajar genjang adalah {volume}")
    if menu == 4:
        print("Anda memilih keluar dari program")
        break