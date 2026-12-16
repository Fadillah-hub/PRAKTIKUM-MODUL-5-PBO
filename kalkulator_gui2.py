import tkinter as tk
from tkinter import messagebox

class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("350x250")

        # Label judul
        self.label = tk.Label(
            root,
            text="Konversi Celsius ke Fahrenheit",
            font=("Arial", 12, "bold")
        )
        self.label.pack(pady=15)

        # Label input
        self.label_input = tk.Label(
            root,
            text="Masukkan Suhu Celsius:"
        )
        self.label_input.pack()

        # Entry input
        self.entry = tk.Entry(root, width=25)
        self.entry.pack(pady=10)

        # Button konversi
        self.button = tk.Button(
            root,
            text="Konversi",
            command=self.konversi
        )
        self.button.pack(pady=5)

        # Button hapus
        self.button_hapus = tk.Button(
            root,
            text="Hapus",
            command=self.hapus
        )
        self.button_hapus.pack(pady=5)

        # Label hasil
        self.hasil = tk.Label(
            root,
            text="Hasil: -",
            font=("Arial", 11)
        )
        self.hasil.pack(pady=10)

    # Fungsi konversi suhu
    def konversi(self):
        nilai = self.entry.get()

        # Validasi input
        if nilai.strip() == "":
            messagebox.showwarning(
                "Peringatan",
                "Masukkan suhu terlebih dahulu!"
            )
            return

        try:
            celsius = float(nilai)
            fahrenheit = (celsius * 9/5) + 32

            self.hasil.config(
                text=f"Hasil: {fahrenheit:.2f} °F"
            )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Input harus berupa angka!"
            )

    # Fungsi menghapus input
    def hapus(self):
        self.entry.delete(0, tk.END)
        self.hasil.config(text="Hasil: -")


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()
