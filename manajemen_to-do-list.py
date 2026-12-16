import tkinter as tk
from tkinter import ttk, messagebox, simpledialog


# A. Class untuk membuat objek tugas
class Tugas:
    def __init__(self, judul, deskripsi):
        self.judul = judul
        self.deskripsi = deskripsi
        self.selesai = False


class AplikasiToDoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List)")
        self.root.geometry("750x480")

        # B. List of objects untuk menyimpan data tugas
        self.daftar_tugas = []

        # Frame input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack(fill=tk.X)

        tk.Label(
            frame_input, text="Nama Tugas:"
        ).grid(row=0, column=0, padx=5, pady=5)

        self.entry_judul = tk.Entry(
            frame_input, width=35
        )
        self.entry_judul.grid(
            row=0, column=1, padx=5, pady=5
        )

        tk.Label(
            frame_input, text="Deskripsi:"
        ).grid(row=1, column=0, padx=5, pady=5)

        self.entry_deskripsi = tk.Entry(
            frame_input, width=35
        )
        self.entry_deskripsi.grid(
            row=1, column=1, padx=5, pady=5
        )

        # Frame tombol
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        # C. Fitur tambah, edit, hapus, dan selesai
        tk.Button(
            frame_tombol,
            text="Tambah Tugas",
            command=self.tambah_tugas
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_tombol,
            text="Edit Tugas",
            command=self.edit_tugas
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_tombol,
            text="Hapus Tugas",
            command=self.hapus_tugas
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            frame_tombol,
            text="Tandai Selesai",
            command=self.tandai_selesai
        ).pack(side=tk.LEFT, padx=5)

        # D. Treeview untuk menampilkan daftar tugas
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        kolom = ("judul", "deskripsi", "status")

        self.tree = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )

        self.tree.heading("judul", text="Nama Tugas")
        self.tree.heading("deskripsi", text="Deskripsi")
        self.tree.heading("status", text="Status")

        self.tree.column("judul", width=180)
        self.tree.column("deskripsi", width=350)
        self.tree.column("status", width=100)

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        # Scrollbar
        scrollbar = ttk.Scrollbar(
            frame_tabel,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        # Label jumlah tugas
        self.label_jumlah = tk.Label(
            root,
            text="Total tugas: 0 | Selesai: 0"
        )
        self.label_jumlah.pack(pady=5)

    # Memperbarui tampilan Treeview
    def perbarui_tampilan(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for indeks, tugas in enumerate(self.daftar_tugas):

            status = (
                "Selesai"
                if tugas.selesai
                else "Belum selesai"
            )

            self.tree.insert(
                "",
                tk.END,
                iid=str(indeks),
                values=(
                    tugas.judul,
                    tugas.deskripsi,
                    status
                )
            )

        jumlah_selesai = sum(
            1 for tugas in self.daftar_tugas
            if tugas.selesai
        )

        self.label_jumlah.config(
            text=(
                f"Total tugas: {len(self.daftar_tugas)} | "
                f"Selesai: {jumlah_selesai}"
            )
        )

    # C1. Menambahkan tugas
    def tambah_tugas(self):

        judul = self.entry_judul.get().strip()
        deskripsi = self.entry_deskripsi.get().strip()

        if not judul:
            messagebox.showwarning(
                "Peringatan",
                "Nama tugas wajib diisi."
            )
            return

        tugas_baru = Tugas(judul, deskripsi)

        self.daftar_tugas.append(tugas_baru)

        self.entry_judul.delete(0, tk.END)
        self.entry_deskripsi.delete(0, tk.END)

        self.perbarui_tampilan()

        messagebox.showinfo(
            "Sukses",
            "Tugas berhasil ditambahkan."
        )

    # Mengambil tugas yang dipilih
    def ambil_indeks_terpilih(self):

        pilihan = self.tree.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas terlebih dahulu."
            )
            return None

        return int(pilihan[0])

    # C2. Menghapus tugas
    def hapus_tugas(self):

        indeks = self.ambil_indeks_terpilih()

        if indeks is None:
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus tugas ini?"
        )

        if konfirmasi:

            del self.daftar_tugas[indeks]

            self.perbarui_tampilan()

            messagebox.showinfo(
                "Sukses",
                "Tugas berhasil dihapus."
            )

    # C3. Mengedit tugas
    def edit_tugas(self):

        indeks = self.ambil_indeks_terpilih()

        if indeks is None:
            return

        tugas = self.daftar_tugas[indeks]

        judul_baru = simpledialog.askstring(
            "Edit Tugas",
            "Nama tugas:",
            initialvalue=tugas.judul,
            parent=self.root
        )

        if judul_baru is None:
            return

        judul_baru = judul_baru.strip()

        if not judul_baru:
            messagebox.showwarning(
                "Peringatan",
                "Nama tugas tidak boleh kosong."
            )
            return

        deskripsi_baru = simpledialog.askstring(
            "Edit Tugas",
            "Deskripsi:",
            initialvalue=tugas.deskripsi,
            parent=self.root
        )

        if deskripsi_baru is None:
            return

        tugas.judul = judul_baru
        tugas.deskripsi = deskripsi_baru.strip()

        self.perbarui_tampilan()

        self.tree.selection_set(str(indeks))

        messagebox.showinfo(
            "Sukses",
            "Tugas berhasil diperbarui."
        )

    # C4. Menandai tugas selesai
    def tandai_selesai(self):

        indeks = self.ambil_indeks_terpilih()

        if indeks is None:
            return

        tugas = self.daftar_tugas[indeks]

        tugas.selesai = not tugas.selesai

        self.perbarui_tampilan()

        self.tree.selection_set(str(indeks))

        if tugas.selesai:
            messagebox.showinfo(
                "Sukses",
                "Tugas ditandai selesai."
            )
        else:
            messagebox.showinfo(
                "Sukses",
                "Status tugas dikembalikan menjadi belum selesai."
            )


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiToDoList(root)
    root.mainloop()