# Implementation Plan: Aplikasi Konversi Jarak (Meter ke Kilometer) dengan Tkinter

**Tujuan:**
Membuat aplikasi desktop berbasis Python menggunakan pustaka Tkinter untuk mengonversi jarak dari satuan Meter ke Kilometer. Aplikasi ini dirancang untuk memenuhi syarat UTS Pemrograman GUI.

## Spesifikasi Kebutuhan

### 1. Pengaturan Jendela (Window)
- **Judul Jendela:** "UTS Pemrograman GUI - [Nama Anda]" (Pastikan placeholder `[Nama Anda]` diganti dengan nama pembuat).
- **Ukuran Jendela:** Responsif dan rapi, disarankan `400x400`.
- **Warna Latar Belakang:** Bukan warna putih standar (misalnya: biru muda, abu-abu muda, dll.) menggunakan `root.configure(bg=...)`.

### 2. Tata Letak (Layouting)
- Menggunakan widget `LabelFrame` untuk mengelompokkan elemen input dan output agar terlihat rapi dan terstruktur.
- Menggunakan geometri manajer `Grid` untuk menyusun `Label` dan `Entry` secara presisi dan sejajar.

### 3. Fitur Utama (Logika)
- **Input:** Sebuah `Entry` widget sebagai tempat pengguna memasukkan nilai angka (dalam satuan Meter).
- **Tombol Konversi:** Tombol bertuliskan "Konversi ke KM".
- **Logika Konversi:** Saat tombol diklik, aplikasi akan:
  1. Mengambil nilai dari `Entry`.
  2. Mengonversi nilai tersebut menjadi angka pecahan (`float`).
  3. Membagi nilai tersebut dengan 1000 untuk mendapatkan hasil konversi dalam satuan Kilometer.
- **Output:** Menampilkan hasil konversi pada widget `Label` dengan format teks yang informatif (Contoh: "Hasil: 5.0 KM").

### 4. Keamanan & Interaksi (Validasi dan Menu)
- **Validasi Input:** Jika pengguna memasukkan karakter selain angka (huruf, simbol) atau membiarkan input kosong, aplikasi harus menangkap error tersebut dan menampilkan `messagebox.showerror` dengan pesan peringatan: "Masukkan angka yang valid!".
- **Menu Bar:** Tambahkan menu bar di bagian atas aplikasi yang berisi opsi "File". Di dalam menu "File", tambahkan perintah "Exit" yang terhubung dengan fungsi penutup aplikasi (`root.quit()` atau `root.destroy()`).

## Rencana Implementasi

**Tahap 1: Persiapan Environment dan Setup Jendela Utama**
- [ ] Buat file Python utama (misalnya `main.py`).
- [ ] Import pustaka `tkinter` dan `tkinter.messagebox`.
- [ ] Inisialisasi jendela utama (`Tk()`).
- [ ] Atur judul jendela, ukuran (`geometry`), dan warna latar belakang.

**Tahap 2: Pembuatan Menu Bar**
- [ ] Buat objek `Menu` utama.
- [ ] Tambahkan menu dropdown "File".
- [ ] Tambahkan opsi "Exit" ke dalam menu "File" dengan command untuk menutup aplikasi.
- [ ] Pasang menu bar ke jendela utama (`root.config(menu=...)`).

**Tahap 3: Desain UI (Layouting dengan LabelFrame dan Grid)**
- [ ] Buat `LabelFrame` di dalam jendela utama untuk mengelompokkan konten dengan judul yang relevan (misal: "Kalkulator Konversi").
- [ ] Di dalam `LabelFrame`, tambahkan label instruksi (misal: "Masukkan jarak dalam Meter:") dan widget `Entry`. Atur posisi menggunakan `grid`.
- [ ] Tambahkan widget `Button` untuk melakukan konversi, tempatkan di bawah baris input.
- [ ] Tambahkan widget `Label` kosong di bawah tombol yang nantinya akan diperbarui dengan teks hasil konversi.

**Tahap 4: Implementasi Logika dan Validasi**
- [ ] Buat fungsi `konversi_jarak()` yang dipanggil saat tombol konversi ditekan.
- [ ] Di dalam fungsi tersebut, gunakan blok `try-except` untuk menangani proses konversi dari string (`Entry.get()`) menjadi angka (`float`).
- [ ] Jika input valid, hitung hasilnya (nilai / 1000) dan perbarui teks pada label output.
- [ ] Jika terjadi `ValueError` (input kosong atau non-angka), tampilkan `messagebox.showerror` dengan teks "Masukkan angka yang valid!".

**Tahap 5: Pengujian Akhir**
- [ ] Uji skenario input angka normal (misal: "5000"). Pastikan hasilnya menampilkan "5.0 KM".
- [ ] Uji skenario input teks acak (misal: "abc"). Pastikan pesan error (messagebox) muncul.
- [ ] Uji skenario input dibiarkan kosong. Pastikan pesan error (messagebox) muncul.
- [ ] Uji fungsionalitas menu "File -> Exit" untuk memastikan aplikasi tertutup dengan benar.

---
**Instruksi Tambahan:**
Tulis kode secara rapi, berikan komentar (docstring/inline comments) pada bagian-bagian penting untuk menjelaskan alur kerja program, dan pastikan kode tersebut fungsional serta bebas dari *bug*.
