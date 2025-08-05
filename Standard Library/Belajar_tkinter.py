# GUI --> Graphical user interface

import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# Init
window = tk.Tk()
window.configure(bg="white") # Warna background
window.geometry("500x300") # Ukurannya
window.resizable(False,False) # (X,Y) | Jadi tidak bisa dibesarkan atau  dikecilkan
window.title("Siapa aku?") 

# Variable
NAMA_DEPAN = tk.StringVar()
NAMA_BELAKANG = tk.StringVar()

# Frame input
frame_input = ttk.Frame(window)
# Penempatan Grid , Pack , Place
frame_input.pack(padx=10,pady=10,fill="x",expand=True)

# Komponen_komponen
# 1.Label nama depan
nama_depan_label = ttk.Label(frame_input,text="Nama Depan :")
nama_depan_label.pack(padx=10,fill="x",expand=True)
# 2. Entry Nama Depan
nama_depan_entry = ttk.Entry(frame_input,textvariable=NAMA_DEPAN)
nama_depan_entry.pack(padx=10,fill="x",expand=True)
# 3.Label nama belakang
nama_belakang_label = ttk.Label(frame_input,text="Nama Belakang :")
nama_belakang_label.pack(padx=10,fill="x",expand=True)
# 4. Entry Nama Belakang
nama_belakang_entry = ttk.Entry(frame_input,textvariable=NAMA_BELAKANG)
nama_belakang_entry.pack(padx=10,fill="x",expand=True)
# 5. Tombol
def tombol_click():
    '''Fungsi ini akan dipanggil oleh tombol'''
    print(NAMA_BELAKANG.get())# Menggunakan get agar mendaptakan nilai yang ad di nama belakang
    pesan = (f"Halo {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Tyampaaan syekali")
    showinfo(title="yo",message=pesan)

tombol_sapa = ttk.Button(frame_input,text="Sapa!",command=tombol_click)
tombol_sapa.pack(padx=10,pady=10,fill="x",expand=True)

# Mainloop Window
window.mainloop()
