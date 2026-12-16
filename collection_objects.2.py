
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"Judul: {self.judul}, Penulis: {self.penulis}, Tahun: {self.tahun}"


# Membuat list berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi", "Tere Liye", 2014),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Hujan", "Tere Liye", 2016),
    Buku("Perahu Kertas", "Dee Lestari", 2009)
]


# Fungsi mencari buku berdasarkan penulis
def cari_buku(nama_penulis):
    hasil = []
    for buku in daftar_buku:
        if buku.penulis.lower() == nama_penulis.lower():
            hasil.append(buku)
    return hasil


# Menampilkan daftar buku
print("=== Daftar Buku ===")
for buku in daftar_buku:
    print(buku.info())


# Mencari buku berdasarkan penulis
nama = input("\nMasukkan nama penulis yang dicari: ")
hasil_pencarian = cari_buku(nama)


# Menampilkan hasil pencarian
print("\n=== Hasil Pencarian ===")
if hasil_pencarian:
    for buku in hasil_pencarian:
        print(buku.info())
else:
    print("Buku tidak ditemukan.")
