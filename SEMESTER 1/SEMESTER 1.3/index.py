orders = []
file_path = "SEMESTER 1.3/nota.txt"

def tambah(nama, jumlah, harga):
    orders.append({"nama": nama, "jumlah": jumlah, "harga": harga})
    print(f"'{nama}' berhasil ditambahkan.\n")

def lihat():
    if not orders:
        print("Belum Ada Orderan.\n")
        return
    print("Daftar Orderan:")
    print("-" * 50)
    for i, item in enumerate(orders):
        print(f"{i + 1}. {item['nama']} - {item['jumlah']} Sachet - Rp {item['harga'] * item['jumlah']:,}")
    print("-" * 50 + "\n")

def ubah(nomor, nama, jumlah, harga):
    if 0 <= nomor < len(orders):
        orders[nomor] = {"nama": nama, "jumlah": jumlah, "harga": harga}
        print(f"Orderan nomor {nomor + 1} berhasil diubah.\n")
    else:
        print("Nomor orderan tidak valid.\n")

def hapus(nomor):
    if 0 <= nomor < len(orders):
        nama = orders[nomor]["nama"]
        del orders[nomor]
        print(f"Orderan {nama} berhasil dihapus.\n")
    else:
        print("Nomor orderan tidak valid.\n")

def totalpes():
    total = 0
    for item in orders:
        total += item["jumlah"] * item["harga"] 
    print("-" * 50 + "\n")
    print(f"Total yang harus dibayar: Rp {total:,}\n")
    print("-" * 50 + "\n") 
    return total 


def cetak():
    if not orders:
        print("Belum ada orderan untuk dicetak.\n")
        return

    total = totalpes()
    with open(file_path, "w") as file:
        file.write("~~~ NOTA PEMBELIAN OBAT APOTEK MAGISTER ~~~\n")
        file.write("-" * 50 + "\n")
        for i, item in enumerate(orders):
            file.write(f"{i + 1}. {item['nama']} - {item['jumlah']} Sachet - Rp {item['harga'] * item['jumlah']:,}\n")
        file.write("-" * 50 + "\n")
        file.write(f"TOTAL : Rp {total:,}\n")
        file.write("TERIMA KASIH SUDAH ORDER!\n")

    print("Struk berhasil dicetak ke file nota.txt\n")