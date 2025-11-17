def datalagubaru():
    listlagu = []
    def daftarlagubaru():
        judullagu = input('Masukkan Judul Lagu : ').upper()
        waktu = int(input('Masukkan Jumlah Waktu Lagu (detik) : '))
        return judullagu, waktu

    def simpanDataLagu(judullagu,waktu):
        listlagu.append(judullagu)
        listlagu.append(waktu)
        print('Lagu berhasil ditambahkan')
        print('-------------------------------------------------')

    judullagu, waktu = daftarlagubaru()
    simpanDataLagu(judullagu, waktu)
    return listlagu

def cetakplaylist(dataplaylistlagu):
    jmldata = 2
    print()
    print('Berikut adalah PlayList Lagu: ')
    print('----------------------------------------------------------')
    print(f'\tJudul Lagu \t|\tJumlah waktu(detik)\t')
    print('----------------------------------------------------------')
    for i in range (len(dataplaylistlagu)):
        print(f'\t  {dataplaylistlagu[i][jmldata-jmldata]}   \t|\t  {dataplaylistlagu[i][jmldata-1]} detik  \t')
        print('----------------------------------------------------------')
        print()

def updatedatalagu(dataplaylistlagu):
    with open('bonlagu.txt', 'w') as bonlagu:
        pass
    for bonlagu in dataplaylistlagu:
        judul = bonlagu[0]
        waktu = bonlagu[1]
        with open('bonlagu.txt', 'a') as bonlagu:
            bonlagu.write(f'\nNama Karyawan : {judul}')
            bonlagu.write(f'\nUmur Karyawan : {waktu}')
            bonlagu.write('\n')

def editLagu(dataplaylistlagu):
    if len(dataplaylistlagu) == 0:
        print('Lagu masih kosong!')
        print()
    else:
        judullagu = input('Masukkan nama lagu yang ingin di edit : ').upper()
        for lagu in dataplaylistlagu:
                if judullagu == lagu[0]:
                    print(f'Data ditemukan {lagu} silahkan edit lagu tersebut')
                    lagu.clear()
                    judullagubaru = input('Masukkan judul lagu yang baru : ').upper()
                    waktu = int(input('Masukkan Jumlah Waktu Lagu (Dalam Detik) : '))
                    lagu.append(judullagubaru)
                    lagu.append(waktu)
                    print('Playlist berhasil di edit')
                    print('-------------------------------------------')
                    print()
                else:
                    print('Lagu tidak ditemukan.')
                    print()

def hapusLagu(dataplaylistlagu):
    judullagu = input('Masukkan judul lagu yang ingin dihapus: ').upper()
    dataDitemukan = False
    
    for i in range(len(dataplaylistlagu)):
        if judullagu == dataplaylistlagu[i][0].upper():
            dataDitemukan = True
            print(f'Lagu ditemukan: {dataplaylistlagu[i]}, silakan hapus lagu tersebut.')
            izin = input('Apakah Anda ingin menghapus lagu ini? y/n: ').lower()
            
            if izin == 'y':
                del dataplaylistlagu[i]
                print('Lagu berhasil dihapus.')
                print()
            else:
                print('Lagu tidak dihapus.')
                print()
            break
    
    if dataDitemukan == False:
        print('Judul lagu tidak ditemukan.')
        print()