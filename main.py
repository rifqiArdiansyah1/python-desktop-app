"""
=============================================================
  UTS Pemrograman GUI - Rifqi Ardiansyah
  Aplikasi Konversi Jarak: Meter → Kilometer
  Dibuat menggunakan Python Tkinter (Modern Edition)
=============================================================
"""

import tkinter as tk
from tkinter import messagebox


# ─────────────────────────────────────────────
# FUNGSI UTAMA: Logika Konversi & UI Helpers
# ─────────────────────────────────────────────
def konversi_jarak():
    """
    Mengambil nilai dari Entry, mengonversinya ke float,
    lalu membaginya dengan 1000 untuk mendapat nilai dalam KM.
    """
    input_nilai = entry_meter.get().strip()

    try:
        meter = float(input_nilai)
        kilometer = meter / 1000

        # Format angka: tampilkan desimal hanya jika perlu
        if kilometer == int(kilometer):
            hasil_str = f"Hasil: {kilometer:.1f} KM"
        else:
            hasil_str = f"Hasil: {kilometer} KM"

        # Perbarui teks label output dengan warna sukses
        label_hasil.config(text=hasil_str, fg=ACCENT_SUCCESS)

    except ValueError:
        messagebox.showerror(
            title="Input Tidak Valid",
            message="Masukkan angka yang valid!"
        )
        label_hasil.config(text="Hasil: -", fg=ACCENT_DANGER)


def reset_input():
    """Bersihkan field input dan reset label hasil."""
    entry_meter.delete(0, tk.END)
    label_hasil.config(text="Hasil: -", fg=TEXT_DIM)
    entry_meter.focus()


def on_hover(btn, color):
    """Efek saat mouse masuk ke area tombol."""
    btn.config(bg=color)


def on_leave(btn, color):
    """Efek saat mouse keluar dari area tombol."""
    btn.config(bg=color)


# ─────────────────────────────────────────────
# TAHAP 1: Inisialisasi & Tema Modern
# ─────────────────────────────────────────────
root = tk.Tk()
root.title("Modern Distance Converter - Rifqi Ardiansyah")

# Ukuran otomatis (responsive)
root.minsize(400, 350) 
root.resizable(True, True)

# Palette Warna Modern (Catppuccin-inspired)
BG_COLOR       = "#1e1e2e"  # Background utama
SURFACE_COLOR  = "#313244"  # Latar belakang card/frame
ACCENT_PRIMARY = "#89b4fa"  # Biru (Aksen utama)
ACCENT_SUCCESS = "#a6e3a1"  # Hijau (Hasil/Berhasil)
ACCENT_DANGER  = "#f38ba8"  # Merah (Error)
TEXT_MAIN      = "#cdd6f4"  # Teks utama
TEXT_DIM       = "#a6adc8"  # Teks redup (secondary)
ENTRY_BG       = "#45475a"  # Background input

root.configure(bg=BG_COLOR)

# ─────────────────────────────────────────────
# TAHAP 2: Header & Custom Menu Bar
# ─────────────────────────────────────────────
# Header Frame
header_frame = tk.Frame(root, bg=BG_COLOR, pady=20)
header_frame.pack(fill="x")

tk.Label(
    header_frame,
    text="DISTANCE CONVERTER",
    font=("Segoe UI", 18, "bold"),
    bg=BG_COLOR,
    fg=ACCENT_PRIMARY
).pack()

tk.Label(
    header_frame,
    text="Simple • Precise • Modern",
    font=("Segoe UI", 9),
    bg=BG_COLOR,
    fg=TEXT_DIM
).pack()

# Custom Menu Bar (Di bawah Judul)
menu_frame = tk.Frame(root, bg=SURFACE_COLOR, height=2)
menu_frame.pack(fill="x", padx=40, pady=(0, 10))

btn_exit = tk.Label(
    menu_frame,
    text="File  ⋮  Exit",
    font=("Segoe UI", 9, "bold"),
    bg=SURFACE_COLOR,
    fg=TEXT_DIM,
    padx=15,
    pady=5,
    cursor="hand2"
)
btn_exit.pack(side="left")
btn_exit.bind("<Button-1>", lambda e: root.destroy())
btn_exit.bind("<Enter>", lambda e: btn_exit.config(fg=ACCENT_DANGER))
btn_exit.bind("<Leave>", lambda e: btn_exit.config(fg=TEXT_DIM))

# ─────────────────────────────────────────────
# TAHAP 3: Main Content Area (LabelFrame)
# ─────────────────────────────────────────────
content_frame = tk.Frame(root, bg=BG_COLOR, padx=40, pady=10)
content_frame.pack(fill="both", expand=True)

lf_input = tk.LabelFrame(
    content_frame,
    text="  Conversion Tool  ",
    font=("Segoe UI", 10, "bold"),
    bg=SURFACE_COLOR,
    fg=ACCENT_PRIMARY,
    bd=0,
    padx=25,
    pady=25
)
lf_input.pack(fill="both", expand=True)

# Grid Layout dalam LabelFrame
tk.Label(
    lf_input,
    text="Distance (Meters)",
    font=("Segoe UI", 10),
    bg=SURFACE_COLOR,
    fg=TEXT_MAIN
).grid(row=0, column=0, sticky="w", pady=(0, 5))

entry_meter = tk.Entry(
    lf_input,
    font=("Segoe UI", 12),
    bg=ENTRY_BG,
    fg="white",
    insertbackground="white",
    relief="flat",
    highlightthickness=1,
    highlightbackground=SURFACE_COLOR,
    highlightcolor=ACCENT_PRIMARY,
    width=25
)
entry_meter.grid(row=1, column=0, pady=(0, 20), ipady=5)
entry_meter.focus()

tk.Label(
    lf_input,
    text="Converted Result",
    font=("Segoe UI", 10),
    bg=SURFACE_COLOR,
    fg=TEXT_MAIN
).grid(row=2, column=0, sticky="w", pady=(0, 5))

label_hasil = tk.Label(
    lf_input,
    text="Hasil: -",
    font=("Segoe UI", 14, "bold"),
    bg=SURFACE_COLOR,
    fg=TEXT_DIM,
    anchor="w"
)
label_hasil.grid(row=3, column=0, sticky="w")

# ─────────────────────────────────────────────
# TAHAP 4: Tombol Aksi (Buttons)
# ─────────────────────────────────────────────
btn_container = tk.Frame(lf_input, bg=SURFACE_COLOR)
btn_container.grid(row=4, column=0, sticky="w", pady=(30, 0))

# Tombol Konversi
btn_konversi = tk.Button(
    btn_container,
    text="Convert Now",
    font=("Segoe UI", 10, "bold"),
    bg=ACCENT_PRIMARY,
    fg=BG_COLOR,
    activebackground="#74c7ec",
    activeforeground=BG_COLOR,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=8,
    command=konversi_jarak
)
btn_konversi.pack(side="left", padx=(0, 10))
btn_konversi.bind("<Enter>", lambda e: on_hover(btn_konversi, "#74c7ec"))
btn_konversi.bind("<Leave>", lambda e: on_leave(btn_konversi, ACCENT_PRIMARY))

# Tombol Reset
btn_reset = tk.Button(
    btn_container,
    text="Reset",
    font=("Segoe UI", 10),
    bg=SURFACE_COLOR,
    fg=TEXT_MAIN,
    activebackground="#45475a",
    activeforeground="white",
    relief="flat",
    highlightthickness=1,
    highlightbackground=TEXT_DIM,
    cursor="hand2",
    padx=20,
    pady=8,
    command=reset_input
)
btn_reset.pack(side="left")
btn_reset.bind("<Enter>", lambda e: on_hover(btn_reset, "#45475a"))
btn_reset.bind("<Leave>", lambda e: on_leave(btn_reset, SURFACE_COLOR))

# Shortcut Enter
root.bind("<Return>", lambda event: konversi_jarak())

# ─────────────────────────────────────────────
# TAHAP 5: Footer
# ─────────────────────────────────────────────
tk.Label(
    root,
    text="Rifqi Ardiansyah • 2026 • Desktop Programming",
    font=("Segoe UI", 8),
    bg=BG_COLOR,
    fg=TEXT_DIM
).pack(side="bottom", pady=15)

root.mainloop()
