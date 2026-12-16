
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"ID: {self.id_pelanggan} | Nama: {self.nama} | Email: {self.email}"


# Membuat dictionary objek pelanggan
daftar_pelanggan = {
    "PL001": Pelanggan("PL001", "Andi", "andi@gmail.com"),
    "PL002": Pelanggan("PL002", "Budi", "budi@gmail.com"),
    "PL003": Pelanggan("PL003", "Citra", "citra@gmail.com")
}


# Fungsi menambah pelanggan
def tambah_pelanggan(id_pelanggan, nama, email):
    if id_pelanggan in daftar_pelanggan:
        print("ID pelanggan sudah terdaftar!")
    else:
        daftar_pelanggan[id_pelanggan] = Pelanggan(
            id_pelanggan, nama, email
        )
        print("Pelanggan berhasil ditambahkan!")


# Fungsi menghapus pelanggan
def hapus_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        del daftar_pelanggan[id_pelanggan]
        print("Pelanggan berhasil dihapus!")
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi mencari pelanggan
def cari_pelanggan(id_pelanggan):
    if id_pelanggan in daftar_pelanggan:
        print("Pelanggan ditemukan:")
        print(daftar_pelanggan[id_pelanggan].info())
    else:
        print("Pelanggan tidak ditemukan!")


# Fungsi menampilkan seluruh pelanggan
def tampilkan_pelanggan():
    print("\n=== Daftar Pelanggan ===")
    for id, pelanggan in daftar_pelanggan.items():
        print(pelanggan.info())


# Menjalankan program
tampilkan_pelanggan()

print("\n=== Menambah Pelanggan ===")
tambah_pelanggan("PL004", "Dina", "dina@gmail.com")

print("\n=== Mencari Pelanggan ===")
cari_pelanggan("PL002")

print("\n=== Menghapus Pelanggan ===")
hapus_pelanggan("PL003")

# Menampilkan daftar setelah perubahan
tampilkan_pelanggan()
