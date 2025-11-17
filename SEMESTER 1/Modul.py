Playlist = []
def Create(Playlist):
    lagu = input(">>> Masukkan lagu : ")
    Playlist.append(lagu)

def Read(Playlist):
    print(Playlist)

def Update(Playlist):
    print("UPDATE PLAYLIST")
    print("="*100)
    print("1. Mengupdate Lagu\n2. Menghapus Lagu\n")
    choiceUpt = int(input(">>> Masukkan pilihan anda : "))
    print("="*100)
    if choiceUpt == 1:
        Lagu = input(">>> Masukkan lagu yang ingin diubah : ")
        if Lagu in Playlist:
            lagu2 = input(">>> Masukkan lagu yang ingin ditambahkan : ")
            Playlist.remove(Lagu)
            Playlist.append(lagu2)
        else:
            print("TIDAK ADA LAGU DI PLAYLIST")
    elif choiceUpt == 2:
        Lagu = input(">>> Masukkan lagu yang ingin dihapus : ")
        Playlist.remove(Lagu)
        print(f"BERHASIL MENGHAPUS {Lagu} dari Playlist")
    else:
        print("ERROR 404")

def Delete(Playlist):
    Lagu = input(">>> Masukkan lagu yang ingin dihapus : ")
    if Lagu in Playlist:
        Playlist.remove(Lagu)
    else:
        print("ERROR 404")