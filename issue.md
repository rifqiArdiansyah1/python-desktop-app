# Rencana Perbaikan UI/UX Aplikasi Konversi Jarak

## Deskripsi
Dokumen ini berisi rencana kerja (roadmap) untuk melakukan perombakan antarmuka pengguna (UI) dan pengalaman pengguna (UX) pada aplikasi desktop Konversi Jarak (Meter ke Kilometer) berbasis Python Tkinter. Tujuannya adalah untuk membuat tampilan menjadi lebih modern, responsif, dan sesuai dengan referensi gambar `modern_distance_converter_v2.png`.

## Checklist Tugas (To-Do)

### 1. Pembaruan Tema Warna (Modern & Minimalis)
- [x] Mengganti palet warna yang lama (Navy/Merah) dengan palet warna yang lebih modern (menyesuaikan dengan nuansa pada referensi `modern_distance_converter_v2.png`).
- [x] Memperbarui warna latar belakang (background) aplikasi dan frame agar lebih segar.
- [x] Mengubah warna kolom input (Entry), teks, dan label keluaran (Output) agar selaras dengan tema baru.
- [x] Mengatur ulang warna tombol dengan kontras yang lebih baik.

### 2. Penyesuaian Ukuran Jendela Otomatis (Responsive)
- [x] Menghapus deklarasi ukuran mutlak seperti `root.geometry("430x320")`.
- [x] Memastikan layout manager (`pack` atau `grid`) dikonfigurasi dengan proporsional agar ukuran aplikasi secara otomatis menyesuaikan dengan besarnya konten.
- [x] Menambahkan batasan minimal ukuran seperti `root.minsize()` dan membiarkan Tkinter menghitung ukuran optimal dari komponen di dalamnya.

### 3. Penambahan Fitur Visual & Estetika (Enhancement)
- [x] **Hover Effects:** Menambahkan efek perubahan warna ketika kursor mouse berada di atas (hover) tombol "Konversi" dan "Reset".
- [x] **Tipografi:** Menggunakan kombinasi font yang lebih rapi (misalnya variasi ukuran dan ketebalan "Segoe UI", "Helvetica", atau font modern lainnya).
- [x] **Padding & Spacing:** Memperbaiki jarak antar elemen (padding `padx`, `pady`) agar terlihat lebih bernapas dan tidak sesak.
- [x] *Catatan:* Penambahan elemen visual ini tidak boleh mengurangi, merusak, atau menghalangi fungsionalitas inti dari kalkulator konversi jarak.

### 4. Relokasi Menu Bar
- [x] Menghapus implementasi standar Menu Bar (`tk.Menu(root)`) yang menempel di bagian window sistem.
- [x] Membuat Frame khusus (Custom Menu Frame) yang bertindak sebagai navigasi menu.
- [x] Meletakkan Custom Menu Frame ini **di bawah** Header/Judul Aplikasi.
- [x] Memindahkan fitur "File -> Exit" ke dalam bentuk tombol atau label (seperti dropdown semu atau inline button) pada Custom Menu Frame tersebut dengan fungsi yang sama (menutup aplikasi).
