import CRUDlagu
dataplaylistlagu = []

print('Selamat datang di program order Playlist Lagu')
def pelanggan():
    nama = input("Masukkan Nama Pelanggan").upper()
pelanggan()

while True :
    print('Silahkan pilih menu operasi yang anda inginkan : ')
    menu = int(input('1. Menambahkan Lagu\n2. Menampilkan Playlist Lagu\n3. Mengupdate Playlist Lagu\n4. Menghapus Playlist Lagu\n5. Keluar\nPilihah anda : '))
    if menu == 1:
        data = int(input('Berapa banyak Lagu yang ingin di tambahkan? '))
        for i in range(data):
            isiDb = CRUDlagu.datalagubaru()
            dataplaylistlagu.append(isiDb)
        CRUDlagu.updatedatalagu(dataplaylistlagu)
    elif menu == 2:
        CRUDlagu.cetakplaylist(dataplaylistlagu)
    elif menu == 3:
        print('Untuk mengupdate lagu pada Playlist, silahkan masukkan judul lagu')
        CRUDlagu.editLagu(dataplaylistlagu)
        CRUDlagu.updatedatalagu(dataplaylistlagu)
    elif menu == 4:
        print('Untuk menghapus lagu pada playlist, silahkan masukkan judul lagu')
        CRUDlagu.hapusLagu(dataplaylistlagu)
        CRUDlagu.updatedatalagu(dataplaylistlagu)
    elif menu == 5:
        print('Anda memilih keluar, Terima kasih')
        CRUDlagu.updatedatalagu(dataplaylistlagu)
        break