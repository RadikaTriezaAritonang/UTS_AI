import fungsikalkulator

while True:
    print("pilihlah program aritmatika \n1. Operasi tambah\n2. Operasi kurang\n3. Operasi bagi\n4. Operasi kali\n5. Operasi pangkat\n6. Operasi modulus\n7. Keluar")
    op=int(input("Masukkan pilihan"))
    
    if op == 1:
        a=int(input("masukkan nilai pertama"))
        b=int(input("masukkan nilai kedua"))
        hasil=fungsikalkulator.tambah(a,b)
        print(f"hasil pertambahan adalah = {hasil}")

    elif op == 2:
        a=int(input("masukkan nilai pertama"))
        b=int(input("masukkan nilai kedua"))
        hasil=fungsikalkulator.kurang(a,b)
        print(f"hasil pengurangan adalah = {hasil}")

    elif op == 3:
        a=int(input("masukkan nilai pertama"))
        b=int(input("masukkan nilai kedua"))
        hasil=fungsikalkulator.bagi(a,b)
        print(f"hasil pembagian adalah = {hasil}")
    
    elif op == 4:
        a=int(input("masukkan nilai pertama"))
        b=int(input("masukkan nilai kedua"))
        hasil=fungsikalkulator.kali(a,b)
        print(f"hasil perkalian adalah = {hasil}")

    elif op == 5:
        a=int(input("masukkan nilai pertama"))
        b=int(input("masukkan nilai kedua"))
        hasil=fungsikalkulator.pangkat(a,b)
        print(f"hasil pangkat adalah = {hasil}")

    elif op == 6:
        a=int(input("masukkan nilai pertama"))
        b=int(input("masukkan nilai kedua"))
        hasil=fungsikalkulator.modulus(a,b)
        print(f"hasil modulus adalah = {hasil}")

    elif op == 7:
        print("anda keluar dari menu operasi")
        break
    else:
        print("anda keluar dari menu operasi")
        break

