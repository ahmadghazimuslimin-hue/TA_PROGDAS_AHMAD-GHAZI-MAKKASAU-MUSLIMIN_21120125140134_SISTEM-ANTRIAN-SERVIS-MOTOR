import tkinter as tk
from tkinter import ttk, messagebox
from queue import Queue

class Antrian:
    def _init_(self, nomor, nama, merk, jenis, plat, detailservis):
        self.nomor = nomor
        self.nama = nama
        self.merk = merk
        self.jenis = jenis
        self.plat = plat
        self.detailservis = detailservis
        self.status = ""   

class QueueAntrian:
    def _init_(self):
        self.queue = Queue()
        self.nomor_terakhir = 0
        self.data_list = []  

    def tambah_antrian(self, nama, merk, jenis, plat, detailservis):
        self.nomor_terakhir += 1
        antrian = Antrian(self.nomor_terakhir, nama, merk, jenis, plat, detailservis)
        self.queue.put(antrian)
        self.data_list.append(antrian)
        return antrian

    def panggil(self):
        if self.queue.empty():
            return None
        orang = self.queue.get()
        orang.status = "✔"
        return orang

    def reset(self):
        self.queue = Queue()
        self.nomor_terakhir = 0
        self.data_list = []

antrian_service = QueueAntrian()

root = tk.Tk()
root.title("Sistem Antrian Service Motor")
root.geometry("1000x700")
root.configure(bg="lightgray")

frame = tk.Frame(root, bg="white", bd=3, relief="groove")
frame.place(x=20, y=20, width=400, height=650)

title = tk.Label(frame, text="Form Antrian Service Motor", font=("Arial", 16, "bold"), bg="white")
title.pack(pady=10)

label_jumlah = tk.Label(frame, text="Total yang mengantri: 0 orang", font=("Arial", 12), bg="white")
label_jumlah.pack(pady=5)


def label_input(text):
    return tk.Label(frame, text=text, font=("Arial", 12), bg="white")



label_input("Nama:").pack()
entry_nama = tk.Entry(frame, width=40)
entry_nama.pack(pady=5)

label_input("Merek Motor:").pack()
entry_merk = tk.Entry(frame, width=40)
entry_merk.pack(pady=5)

label_input("Jenis Motor:").pack()
entry_jenis = tk.Entry(frame, width=40)
entry_jenis.pack(pady=5)

label_input("Plat Nomor:").pack()
entry_plat = tk.Entry(frame, width=40)
entry_plat.pack(pady=5)

label_input("Detail Servis:").pack()
entry_detailservis = tk.Entry(frame, width=40)
entry_detailservis.pack(pady=5)


def update_jumlah():
    label_jumlah.config(text=f"Total yang mengantri: {antrian_service.queue.qsize()} orang")


def refresh_table():
    for item in table.get_children():
        table.delete(item)

    for d in antrian_service.data_list:
        table.insert("", "end", values=(
            d.nomor, d.nama, d.merk, d.jenis, d.plat, d.detailservis, d.status
        ))


def simpan_data():
    nama = entry_nama.get()
    merk = entry_merk.get()
    jenis = entry_jenis.get()
    plat = entry_plat.get()
    detail = entry_detailservis.get()

    if not (nama and merk and jenis and plat and detail):
        messagebox.showerror("Error", "Semua data harus diisi!")
        return

    orang = antrian_service.tambah_antrian(nama, merk, jenis, plat, detail)

    label_hasil.config(
        text=f"Nomor Antrian Anda: {orang.nomor}\nSilakan menunggu panggilan."
    )

    update_jumlah()
    refresh_table()

    entry_nama.delete(0, tk.END)
    entry_merk.delete(0, tk.END)
    entry_jenis.delete(0, tk.END)
    entry_plat.delete(0, tk.END)
    entry_detailservis.delete(0, tk.END)


btn_simpan = tk.Button(frame, text="Ambil Nomor Antrian", font=("Arial", 12), command=simpan_data)
btn_simpan.pack(pady=10)

label_hasil = tk.Label(frame, text="", font=("Arial", 12), bg="white")
label_hasil.pack(pady=10)

frame2 = tk.Frame(root, bg="white", bd=3, relief="groove")
frame2.place(x=440, y=20, width=650, height=500)

tk.Label(frame2, text="Daftar Antrian", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

columns = ("antrian", "nama", "merk", "jenis", "plat", "detail", "status")
table = ttk.Treeview(frame2, columns=columns, show="headings", height=18)

for col, title in zip(columns,
                      ["No", "Nama", "Merk", "Jenis", "Plat", "Detail Servis", "Status"]):
    table.heading(col, text=title)

table.column("antrian", width=40)
table.column("nama", width=120)
table.column("merk", width=90)
table.column("jenis", width=90)
table.column("plat", width=90)
table.column("detail", width=140)
table.column("status", width=60)

table.pack()

frame3 = tk.Frame(root, bg="white", bd=3, relief="groove")
frame3.place(x=440, y=530, width=650, height=140)

label_panggilan = tk.Label(frame3, text="Sedang Dipanggil: -", font=("Arial", 16, "bold"), bg="white", fg="red")
label_panggilan.pack(pady=10)


def panggil_antrian():
    orang = antrian_service.panggil()
    if orang is None:
        messagebox.showinfo("Info", "Tidak ada antrian!")
        return

    label_panggilan.config(text=f"Sedang Dipanggil: {orang.nomor}")
    refresh_table()
    update_jumlah()


btn_panggil = tk.Button(frame3, text="Panggil Antrian Berikutnya", font=("Arial", 12), command=panggil_antrian)
btn_panggil.pack(pady=5)


def reset_antrian():
    if messagebox.askyesno("Konfirmasi", "Yakin reset semua antrian?"):
        antrian_service.reset()
        refresh_table()
        update_jumlah()
        label_panggilan.config(text="Sedang Dipanggil: -")
        label_hasil.config(text="")


btn_reset = tk.Button(frame3, text="Reset Semua Antrian", font=("Arial", 12), bg="#ff4444", fg="white",
                      command=reset_antrian)
btn_reset.pack(pady=5)

root.mainloop()