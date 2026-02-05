import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

BIAYA_PER_JAM = 2000

def hitung_biaya():
    try:
        plat = entry_plat.get()
        waktu_masuk = datetime.strptime(entry_masuk.get(), "%H:%M")
        waktu_keluar = datetime.strptime(entry_keluar.get(), "%H:%M")

        durasi = (waktu_keluar - waktu_masuk).seconds / 3600
        durasi = max(1, int(durasi))  # minimal 1 jam
        biaya = durasi * BIAYA_PER_JAM

        tree.insert("", "end", values=(plat, entry_masuk.get(), entry_keluar.get(), f"Rp {biaya:,}"))

        entry_plat.delete(0, tk.END)
        entry_masuk.delete(0, tk.END)
        entry_keluar.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Format waktu salah! (HH:MM)")

# Window utama
root = tk.Tk()
root.title("Aplikasi Parkir Kelompok 6")
root.geometry("750x400")

# ===== INPUT =====
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="No Plat Polisi").grid(row=0, column=0, sticky="w")
entry_plat = tk.Entry(frame_input)
entry_plat.grid(row=0, column=1)

tk.Label(frame_input, text="Waktu Masuk (HH:MM)").grid(row=1, column=0, sticky="w")
entry_masuk = tk.Entry(frame_input)
entry_masuk.grid(row=1, column=1)

tk.Label(frame_input, text="Waktu Keluar (HH:MM)").grid(row=2, column=0, sticky="w")
entry_keluar = tk.Entry(frame_input)
entry_keluar.grid(row=2, column=1)

tk.Button(frame_input, text="Hitung", command=hitung_biaya).grid(row=3, column=1, pady=5)

# ===== BIAYA PER JAM =====
tk.Label(root, text="Biaya Per Jam", font=("Arial", 12)).pack()
tk.Label(root, text="Rp. 2.000", fg="red", font=("Arial", 20, "bold")).pack()

# ===== TABEL =====
columns = ("Plat", "Masuk", "Keluar", "Biaya")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.pack(pady=10)

root.mainloop()
