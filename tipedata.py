data = []
print("Anda berhasil menjalankan operasi")
while True :
    print("Silahkan pilih operasi yang ingin dijalankan \n 1. Masukkan Data \n 2. Tampilkan Data \n 3. Keluar dari operasi")
    menu = input("Pilih opsi yang ingin anda operasikan : ")
    if menu == '1':
        databaru = input("Masukkan data yang ingin anda masukkan : ")
        data.append(databaru)
    elif menu == '2' :
        print("Berikut adalah isi data")
        print(data)
    else :
        print("Anda keluar dari operasi")
        break
        