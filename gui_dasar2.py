
import tkinter as tk
from tkinter import messagebox


class AplikasiGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Data Nama")
        self.root.geometry("350x250")

        # Label
        self.label = tk.Label(
            root,
            text="Masukkan Nama Anda",
            font=("Arial", 12)
        )
        self.label.pack(pady=10)

        # Entry
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)

        # Button tampilkan
        self.button = tk.Button(
            root,
            text="Tampilkan",
            command=self.tampilkan_nama
        )
        self.button.pack(pady=5)

        # Button hapus
        self.button_hapus = tk.Button(
            root,
            text="Hapus",
            command=self.hapus_nama
        )
        self.button_hapus.pack(pady=5)

    # Fungsi menampilkan nama
    def tampilkan_nama(self):
        nama = self.entry.get()

        if nama:
            messagebox.showinfo("Informasi", f"Nama Anda: {nama}")
        else:
            messagebox.showwarning(
                "Peringatan",
                "Silakan masukkan nama terlebih dahulu!"
            )

    # Fungsi menghapus isi Entry
    def hapus_nama(self):
        self.entry.delete(0, tk.END)


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUI(root)
    root.mainloop()
