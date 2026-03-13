import tkinter as tk
from tkinter import messagebox
import tkinter.ttk as ttk

# Daftar barang dan harga
DAFTAR_BARANG = [
    ("Buku Tulis", 5000),
    ("Pulpen", 3000),
    ("Pensil", 2500),
    ("Penghapus", 2000),
    ("Penggaris", 4000),
    ("Spidol", 6000),
    ("Map", 3500),
    ("Stabilo", 7000),
    ("Kertas HVS", 8000),
    ("Binder",  9000)
]

# Fungsi untuk halaman utama (transaksi)
def show_kasir_window():
    login_window.destroy()

    def update_harga(event=None):
        idx = combo_barang.current()
        if idx >= 0:
            entry_harga.config(state="normal")
            entry_harga.delete(0, tk.END)
            entry_harga.insert(0, str(DAFTAR_BARANG[idx][1]))
            entry_harga.config(state="readonly")

    def hitung_total():
        nama = entry_nama.get()
        barang_idx = combo_barang.current()
        if barang_idx == -1:
            messagebox.showerror("Error", "Pilih barang terlebih dahulu!")
            return
        barang, harga = DAFTAR_BARANG[barang_idx]
        try:
            jumlah = int(entry_jumlah.get())
            bayar = int(entry_bayar.get())
        except ValueError:
            messagebox.showerror("Error", "Jumlah dan uang harus berupa angka!")
            return
        total = jumlah * harga
        kembali = bayar - total

        struk = (
            f"Nama Pembeli : {nama}\n"
            f"{'-'*35}\n"
            f"Nama Barang  : {barang}\n"
            f"Harga Satuan : Rp. {harga}\n"
            f"Jumlah Barang: {jumlah}\n"
            f"{'-'*35}\n"
            f"Total        : Rp. {total}\n"
            f"Tunai        : Rp. {bayar}\n"
            f"Kembali      : Rp. {kembali}\n"
            f"{'-'*35}\n"
            f"\nTerima Kasih Telah Berbelanja!!"
        )

        # --- Window Invoice dengan tombol keluar ---
        invoice_win = tk.Toplevel(root)
        invoice_win.title("Struk Pembelian")
        invoice_win.geometry("340x340")
        invoice_win.configure(bg="#f0f4f8")
        invoice_win.resizable(False, False)

        tk.Label(invoice_win, text="STRUK", font=("Arial", 14, "bold"), bg="#f0f4f8", fg="#4caf50").pack(pady=(15, 5))
        text_box = tk.Text(invoice_win, width=38, height=13, font=("Consolas", 10), bg="#f0f4f8", bd=0)
        text_box.pack(padx=10)
        text_box.insert(tk.END, struk)
        text_box.config(state="disabled")

        def ok_invoice():
            invoice_win.destroy()  # Hanya tutup window invoice
        tk.Button(invoice_win, text="OK", command=ok_invoice, bg="#4caf50", fg="white", width=15).pack(pady=15)

    root = tk.Tk()
    root.title("Aplikasi Kasir by@Andika")
    root.geometry("500x600")  # <-- Perbesar tinggi window agar semua barang tampil
    root.configure(bg="#f0f4f8")

    # Frame utama
    frame = tk.Frame(root, bg="#f0f4f8")
    frame.pack(padx=20, pady=20, fill="both", expand=True)

    # Nama Pembeli
    tk.Label(frame, text="Nama Pembeli:", bg="#f0f4f8").grid(row=0, column=0, sticky="w", pady=5)
    entry_nama = tk.Entry(frame, width=25)
    entry_nama.grid(row=0, column=1, pady=5, sticky="ew")

    # Pilih Barang
    tk.Label(frame, text="Nama Barang:", bg="#f0f4f8").grid(row=1, column=0, sticky="w", pady=5)
    combo_barang = ttk.Combobox(frame, values=[f"{b[0]} (Rp. {b[1]})" for b in DAFTAR_BARANG], state="readonly", width=22)
    combo_barang.grid(row=1, column=1, pady=5, sticky="ew")
    combo_barang.bind("<<ComboboxSelected>>", update_harga)

    # Harga (otomatis)
    tk.Label(frame, text="Harga Satuan:", bg="#f0f4f8").grid(row=2, column=0, sticky="w", pady=5)
    entry_harga = tk.Entry(frame, width=25, state="readonly")
    entry_harga.grid(row=2, column=1, pady=5, sticky="ew")

    # Jumlah Produk
    tk.Label(frame, text="Jumlah Produk:", bg="#f0f4f8").grid(row=3, column=0, sticky="w", pady=5)
    entry_jumlah = tk.Entry(frame, width=25)
    entry_jumlah.grid(row=3, column=1, pady=5, sticky="ew")

    # Uang Pembeli
    tk.Label(frame, text="Uang Pembeli:", bg="#f0f4f8").grid(row=4, column=0, sticky="w", pady=5)
    entry_bayar = tk.Entry(frame, width=25)
    entry_bayar.grid(row=4, column=1, pady=5, sticky="ew")

    # Tombol Total
    tk.Button(frame, text="Hitung Total", command=hitung_total, bg="#4caf50", fg="white", width=20).grid(row=5, column=0, columnspan=2, pady=15)

    # Daftar Barang (Tabel)
    tabel_frame = tk.LabelFrame(frame, text="Daftar Barang & Harga", bg="#f0f4f8")
    tabel_frame.grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")

    # Hitung lebar harga terpanjang (jumlah digit + "Rp. " + pemisah ribuan)
    harga_terpanjang = max(len(f"Rp. {harga:,}") for _, harga in DAFTAR_BARANG)
    width_harga = harga_terpanjang + 2
    width_nama = max(len(f"{i+1}. {nama}") for i, (nama, _) in enumerate(DAFTAR_BARANG)) + 2

    for i, (nama, harga) in enumerate(DAFTAR_BARANG):
        tk.Label(
            tabel_frame,
            text=f"{i+1}. {nama}",
            width=width_nama,
            anchor="w",
            bg="#f0f4f8"
        ).grid(row=i, column=0, sticky="w", padx=(8,2), pady=2)
        # Format harga dengan padding kanan agar rata
        harga_str = f"Rp. {harga:,}".rjust(harga_terpanjang)
        tk.Label(
            tabel_frame,
            text=harga_str,
            width=width_harga,
            anchor="e",
            bg="#f0f4f8"
        ).grid(row=i, column=1, sticky="e", padx=(2,8), pady=2)

    # Tombol Keluar di bawah tabel
    def keluar():
        root.destroy()
    tk.Button(frame, text="Keluar", command=keluar, bg="#e53935", fg="white", width=20).grid(
        row=7, column=0, columnspan=2, pady=(10, 0)
    )

    frame.columnconfigure(1, weight=1)
    root.mainloop()

# ---------------- LOGIN WINDOW ----------------
def toggle_password():
    if var_show_password.get():
        entry_pass.config(show="")
    else:
        entry_pass.config(show="*")

login_attempts = [0]

def login():
    username = entry_user.get()
    password = entry_pass.get()
    if username == "1" and password == "1":
        show_kasir_window()
    else:
        login_attempts[0] += 1
        if login_attempts[0] >= 3:
            messagebox.showerror("Login Gagal", "Kesempatan login habis!, silakan coba lagi nanti.")
            login_window.destroy()
        else:
            messagebox.showerror("Login Gagal", f"Username atau Password salah! Percobaan ke-{login_attempts[0]}/3")

login_window = tk.Tk()
login_window.title("LOGIN!")
login_window.geometry("300x230")
login_window.configure(bg="#1e1e1e")

tk.Label(login_window, text="Username", bg="#1e1e1e", fg="#00bcd4", font=("Arial", 10, "bold")).pack(pady=(15, 5))
entry_user = tk.Entry(login_window, width=25)
entry_user.pack(pady=5)

tk.Label(login_window, text="Password", bg="#1e1e1e", fg="#00bcd4", font=("Arial", 10, "bold")).pack(pady=5)
entry_pass = tk.Entry(login_window, show="*", width=25)
entry_pass.pack(pady=5)

var_show_password = tk.IntVar()
check_show = tk.Checkbutton(login_window, text="Tampilkan Password", variable=var_show_password,
                            command=toggle_password, bg="#1e1e1e", fg="white", activebackground="#1e1e1e",
                            selectcolor="#1e1e1e")
check_show.pack(pady=5)

login_btn = tk.Button(login_window, text="Login", bg="#4caf50", fg="white", width=12, command=login)
login_btn.pack(pady=10)

login_window.mainloop()