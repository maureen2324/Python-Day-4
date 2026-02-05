import tkinter as tk
from tkinter import messagebox

# fungsi hitung total
def hitung_total():
    try:
        harga = float(entry_harga.get())
        qty = int(entry_qty.get())
        total = harga * qty
        label_total.config(text=f"Total: Rp {total:,.2f}")
    except ValueError:
        messagebox.showerror("Error", "Masukkan harga dan kuantitas dengan benar!")

# window utama
root = tk.Tk()
root.title("Program Kasir")
root.geometry("300x200")

# label & entry harga
tk.Label(root, text="Harga:").pack(pady=5)
entry_harga = tk.Entry(root)
entry_harga.pack()

#g
# label & entry kuantitas
tk.Label(root, text="Kuantitas:").pack(pady=5)
entry_qty = tk.Entry(root)
entry_qty.pack()

# tombol hitung
tk.Button(root, text="Hitung Total", command=hitung_total).pack(pady=10)

# label total
label_total = tk.Label(root, text="Total: Rp 0.00")
label_total.pack()

# jalankan aplikasi
root.mainloop()
