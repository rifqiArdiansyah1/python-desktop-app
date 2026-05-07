"""
=============================================================
  UTS Pemrograman GUI - Rifqi Ardiansyah
  Aplikasi Konversi Jarak: Meter → Kilometer
  Dibuat menggunakan Python Tkinter
=============================================================
"""

import tkinter as tk
from tkinter import messagebox


# ─────────────────────────────────────────────
# FUNGSI UTAMA: Logika Konversi
# ─────────────────────────────────────────────
def konversi_jarak():
    """
    Mengambil nilai dari Entry, mengonversinya ke float,
    lalu membaginya dengan 1000 untuk mendapat nilai dalam KM.
    Menampilkan hasil pada label_hasil.
    Jika input tidak valid, tampilkan messagebox error.
    """
    input_nilai = entry_meter.get().strip()

    try:
        # Coba konversi input ke float; ValueError jika gagal
        meter = float(input_nilai)
        kilometer = meter / 1000

        # Format angka: tampilkan desimal hanya jika perlu
        if kilometer == int(kilometer):
            hasil_str = f"Hasil: {kilometer:.1f} KM"
        else:
            hasil_str = f"Hasil: {kilometer} KM"

        # Perbarui teks label output
        label_hasil.config(text=hasil_str, fg="#2ecc71")

    except ValueError:
        # Input kosong atau bukan angka
        messagebox.showerror(
            title="Input Tidak Valid",
            message="Masukkan angka yang valid!"
        )
        label_hasil.config(text="Hasil: -", fg="#e74c3c")


def reset_input():
    """Bersihkan field input dan reset label hasil."""
    entry_meter.delete(0, tk.END)
    label_hasil.config(text="Hasil: -", fg="#bdc3c7")
    entry_meter.focus()


# ─────────────────────────────────────────────
# TAHAP 1: Inisialisasi Jendela Utama
# ─────────────────────────────────────────────
root = tk.Tk()
root.title("UTS Pemrograman GUI - Rifqi Ardiansyah")
root.geometry("430x320")
root.resizable(False, False)

# Warna latar belakang (bukan putih standar)
BG_COLOR      = "#1a1a2e"   # navy gelap
FRAME_BG      = "#16213e"   # biru sangat gelap
ACCENT        = "#0f3460"   # biru tua
HIGHLIGHT     = "#e94560"   # merah cerah / aksen
TEXT_COLOR    = "#eaeaea"   # putih susu
ENTRY_BG      = "#0f3460"
ENTRY_FG      = "#ffffff"
BTN_CONVERT   = "#e94560"
BTN_RESET     = "#444466"

root.configure(bg=BG_COLOR)

# ─────────────────────────────────────────────
# TAHAP 2: Menu Bar  (File → Exit)
# ─────────────────────────────────────────────
menu_bar = tk.Menu(root)

menu_file = tk.Menu(menu_bar, tearoff=0, bg=ACCENT, fg=TEXT_COLOR,
                    activebackground=HIGHLIGHT, activeforeground="white")
menu_file.add_command(label="Exit", command=root.destroy)

menu_bar.add_cascade(label="File", menu=menu_file)
root.config(menu=menu_bar)

# ─────────────────────────────────────────────
# TAHAP 3: Header / Judul Aplikasi
# ─────────────────────────────────────────────
header_frame = tk.Frame(root, bg=HIGHLIGHT, pady=10)
header_frame.pack(fill="x")

tk.Label(
    header_frame,
    text="⚡ Kalkulator Konversi Jarak",
    font=("Segoe UI", 14, "bold"),
    bg=HIGHLIGHT,
    fg="white"
).pack()

tk.Label(
    header_frame,
    text="Meter  →  Kilometer",
    font=("Segoe UI", 9),
    bg=HIGHLIGHT,
    fg="#ffe0e0"
).pack()

# ─────────────────────────────────────────────
# TAHAP 3: LabelFrame + Grid Layout
# ─────────────────────────────────────────────
lf_input = tk.LabelFrame(
    root,
    text="  Input Konversi  ",
    font=("Segoe UI", 10, "bold"),
    bg=FRAME_BG,
    fg=TEXT_COLOR,
    bd=2,
    relief="groove",
    padx=20,
    pady=15
)
lf_input.pack(fill="both", expand=True, padx=20, pady=15)

# Baris 0: Label keterangan + Entry
tk.Label(
    lf_input,
    text="Jarak (Meter)  :",
    font=("Segoe UI", 10),
    bg=FRAME_BG,
    fg=TEXT_COLOR,
    anchor="e"
).grid(row=0, column=0, sticky="e", pady=6)

entry_meter = tk.Entry(
    lf_input,
    font=("Segoe UI", 11),
    bg=ENTRY_BG,
    fg=ENTRY_FG,
    insertbackground="white",
    relief="flat",
    bd=4,
    width=18
)
entry_meter.grid(row=0, column=1, padx=(10, 0), pady=6, sticky="w")
entry_meter.focus()   # fokus otomatis saat aplikasi dibuka

# Baris 1: Label "Hasil" (output)
tk.Label(
    lf_input,
    text="Hasil Konversi :",
    font=("Segoe UI", 10),
    bg=FRAME_BG,
    fg=TEXT_COLOR,
    anchor="e"
).grid(row=1, column=0, sticky="e", pady=6)

label_hasil = tk.Label(
    lf_input,
    text="Hasil: -",
    font=("Segoe UI", 11, "bold"),
    bg=FRAME_BG,
    fg="#bdc3c7",
    anchor="w",
    width=18
)
label_hasil.grid(row=1, column=1, padx=(10, 0), pady=6, sticky="w")

# Konfigurasi kolom agar proporsional
lf_input.columnconfigure(0, weight=1)
lf_input.columnconfigure(1, weight=2)

# ─────────────────────────────────────────────
# TAHAP 3: Tombol Aksi
# ─────────────────────────────────────────────
btn_frame = tk.Frame(lf_input, bg=FRAME_BG)
btn_frame.grid(row=2, column=0, columnspan=2, pady=(12, 4))

btn_konversi = tk.Button(
    btn_frame,
    text="⟳  Konversi ke KM",
    font=("Segoe UI", 10, "bold"),
    bg=BTN_CONVERT,
    fg="white",
    activebackground="#c0392b",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=16,
    pady=6,
    command=konversi_jarak
)
btn_konversi.pack(side="left", padx=(0, 8))

btn_reset = tk.Button(
    btn_frame,
    text="✕  Reset",
    font=("Segoe UI", 10),
    bg=BTN_RESET,
    fg="white",
    activebackground="#666688",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=14,
    pady=6,
    command=reset_input
)
btn_reset.pack(side="left")

# Izinkan tekan Enter untuk konversi langsung
root.bind("<Return>", lambda event: konversi_jarak())

# ─────────────────────────────────────────────
# TAHAP 3: Footer
# ─────────────────────────────────────────────
tk.Label(
    root,
    text="UTS Pemrograman GUI  •  Rifqi Ardiansyah  •  2026",
    font=("Segoe UI", 7),
    bg=BG_COLOR,
    fg="#555577"
).pack(side="bottom", pady=4)

# ─────────────────────────────────────────────
# TAHAP 1: Jalankan Event Loop
# ─────────────────────────────────────────────
root.mainloop()
