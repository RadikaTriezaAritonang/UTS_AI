import Modul as mod
import os
from datetime import datetime as dt

Playlist = []
file_path = 'Data.txt'

def Display():
    print("\t\t\t ========================================")
    print("\t\t\t\t        SPOTIPOD")
    print("\t\t\t ========================================")
    print("="*100)
    user = input(">>> User : ")
    password = input(">>> Pass : ")
    if password == '123':
        print("="*100)
        print("LOGIN BERHASIL...")
        print("="*100)
    else:
        print("ERROR 404...")

def Menu(file_path):
    print("\t\t\t   SELAMAT DATANG DI MENU SPOTIPOD")
    print("="*100)
    print("Fitur-Fitur yang Tersedia")
    print("1.Create Playlist\n2.Lihat Playlist\n3.Update Playlist\n4.Hapus Playlist")
    while True:
        print("="*100)
        choice = int(input(">>> Masukkan pilihan anda : "))
        print("="*100)
        if choice == 1:
            mod.Create(Playlist)
            History(file_path)
            continued = input(">>> Lanjut (y/n) : ").lower()
            if continued != 'y':
                os.system("clear")
                print("TERIMA KASIH SUDAH MENGGUNAKAN PROGRAM KAMI...")
                print("SYSTEM OUT...")
                if os.path.exists(file_path):
                    os.remove(file_path)
                break
            elif continued == 'y':
                pass
            else:
                print("ERROR 404...")
        elif choice == 2:
            mod.Read(Playlist)
            continued = input(">>> Lanjut (y/n) : ").lower()
            if continued != 'y':
                os.system("clear")
                print("TERIMA KASIH SUDAH MENGGUNAKAN PROGRAM KAMI...")
                print("SYSTEM OUT...")
                if os.path.exists(file_path):
                    os.remove(file_path)
                break
            elif continued == 'y':
                pass
            else:
                print("ERROR 404...")
        elif choice == 3:
            mod.Update(Playlist)
            History(file_path)
            continued = input(">>> Lanjut (y/n) : ").lower()
            if continued != 'y':
                os.system("clear")
                print("TERIMA KASIH SUDAH MENGGUNAKAN PROGRAM KAMI...")
                print("SYSTEM OUT...")
                if os.path.exists(file_path):
                    os.remove(file_path)
                break
            elif continued == 'y':
                pass
            else:
                print("ERROR 404...")
        elif choice == 4:
            mod.Delete(Playlist)
            History(file_path)
            continued = input(">>> Lanjut (y/n) : ").lower()
            if continued != 'y':
                os.system("clear")
                print("TERIMA KASIH SUDAH MENGGUNAKAN PROGRAM KAMI...")
                print("SYSTEM OUT...")
                if os.path.exists(file_path):
                    os.remove(file_path)
                break
            elif continued == 'y':
                pass
            else:
                print("ERROR 404...")
    if os.path.exists(file_path):
        os.remove(file_path)

def History(file_path):
    with open(file_path,'a') as file:
        current_time = dt.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"Playlist History (disimpan pada waktu {current_time}): \n")
        index = 1
        for item in Playlist:
            file.write(f"{index}. {item}\n")
            index += 1
        file.write("\n")
    print("Data Playlist telah disimpan...")

Display()
Menu(file_path)