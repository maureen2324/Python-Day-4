import tkinter as tk
from tkinter import messagebox

def simpan_data():
    data = {
        "Nama Lengkap": entry_nama.get(),
        "Tanggal Lahir": entry_ttl.get(),
        "Asal Sekolah": entry_sekolah.get(),
        "NISN": entry_nisn.get(),
        "Nama Ayah": entry_ayah.get(),
        "Nama Ibu": entry_ibu.get(),
        "No HP": entry_hp.get(),
        "Alamat": text_alamat.get("1.0", tk.END).strip()
    }

    messagebox.showinfo("Data Tersimpan", "Data siswa berhasil disimpan!")

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_ttl.delete(0, tk.END)
    entry_sekolah.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_hp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

# Window utama
root = tk.Tk()
root.title("MainWindow")
root.geometry("500x550")
root.configure(bg="#eaeaea")

# Judul
judul = tk.Label(
    root,
    text="DATA SISWA BARU",
    font=("Arial", 16, "bold"),
    bg="#7fe7e7",
    pady=10
)
judul.pack(fill="x")

frame = tk.Frame(root, bg="#eaeaea", padx=20, pady=20)
frame.pack(fill="both", expand=True)

def buat_label_entry(text, row):
    tk.Label(frame, text=text, bg="#eaeaea").grid(row=row, column=0, sticky="w")
    entry = tk.Entry(frame, width=40)
    entry.grid(row=row, column=1, pady=5)
    return entry

entry_nama = buat_label_entry("Nama Lengkap", 0)
entry_ttl = buat_label_entry("Tanggal Lahir", 1)
entry_sekolah = buat_label_entry("Asal Sekolah", 2)
entry_nisn = buat_label_entry("NISN", 3)
entry_ayah = buat_label_entry("Nama Ayah", 4)
entry_ibu = buat_label_entry("Nama Ibu", 5)
entry_hp = buat_label_entry("Nomor Telepon / HP", 6)

tk.Label(frame, text="Alamat", bg="#eaeaea").grid(row=7, column=0, sticky="nw")
text_alamat = tk.Text(frame, width=30, height=4)
text_alamat.grid(row=7, column=1, pady=5)

# Tombol
frame_btn = tk.Frame(root, bg="#7fe7e7", pady=10)
frame_btn.pack(fill="x")

btn_hapus = tk.Button(frame_btn, text="Hapus", bg="#e76f51", fg="white", width=10, command=hapus_data)
btn_hapus.pack(side="right", padx=10)

btn_simpan = tk.Button(frame_btn, text="Simpan", bg="#f4a261", fg="white", width=10, command=simpan_data)
btn_simpan.pack(side="right")

root.mainloop()
