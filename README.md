
@'
# SISTEM KASIR SEDERHANA
### Implementasi Object-Oriented Programming (OOP) Menggunakan Python

<p align="center">
  <strong>Aplikasi Kasir Berbasis Command Line Interface (CLI)</strong>
</p>

---

## Identitas Mahasiswa

| Keterangan | Informasi |
|---|---|
| Nama | Muhammad Owal Nifka |
| NPM | 23105111113 |
| Kelas | FTI 5.5 |
| Mata Kuliah | Pemrograman Berorientasi Objek |
| Bahasa Pemrograman | Python 3 |

---

## 1. Deskripsi Proyek

Sistem Kasir Sederhana merupakan aplikasi berbasis Command Line Interface (CLI) yang dikembangkan menggunakan bahasa pemrograman Python dengan menerapkan konsep Object-Oriented Programming (OOP).

Aplikasi ini dirancang untuk mensimulasikan proses transaksi penjualan pada sebuah toko. Pengguna dapat melihat daftar produk, memasukkan produk ke keranjang belanja, menghitung total pembayaran, melakukan pembayaran, melihat struk, serta memeriksa riwayat transaksi.

Proyek ini dibuat sebagai implementasi konsep dasar pemrograman berorientasi objek, khususnya Class, Object, Attribute, Method, Encapsulation, Inheritance, dan Polymorphism.

## 2. Tujuan Pengembangan

1. Memahami penerapan konsep Object-Oriented Programming menggunakan Python.
2. Mengimplementasikan class dan object dalam sebuah program.
3. Memahami penggunaan encapsulation untuk melindungi atribut.
4. Menerapkan inheritance melalui class turunan.
5. Memahami polymorphism melalui penggunaan method yang sama dengan perilaku berbeda.
6. Membangun aplikasi transaksi sederhana yang dapat dijalankan melalui terminal.

## 3. Fitur Aplikasi

| No. | Fitur | Keterangan |
|---|---|---|
| 1 | Daftar Produk | Menampilkan seluruh produk beserta harga dan stok. |
| 2 | Keranjang Belanja | Menambahkan produk dan menentukan jumlah pembelian. |
| 3 | Perhitungan Total | Menghitung subtotal dan total pembayaran. |
| 4 | Diskon | Memberikan diskon berdasarkan jumlah pembelian. |
| 5 | Pembayaran | Memproses pembayaran dan menghitung uang kembalian. |
| 6 | Struk Pembayaran | Menampilkan rincian transaksi yang berhasil. |
| 7 | Riwayat Transaksi | Menampilkan transaksi yang telah berhasil dilakukan. |
| 8 | Manajemen Stok | Mengurangi stok produk setelah transaksi berhasil. |

## 4. Penerapan Konsep OOP

### A. Class dan Object

Class digunakan sebagai cetak biru untuk membuat objek. Pada aplikasi ini terdapat beberapa class utama:

- `Produk`: Mengelola informasi produk.
- `ProdukMakanan`: Class turunan untuk produk makanan.
- `ProdukMinuman`: Class turunan untuk produk minuman.
- `ItemTransaksi`: Mengelola rincian produk dalam transaksi.
- `Kasir`: Mengelola keranjang, pembayaran, dan riwayat transaksi.

### B. Attribute dan Method

Attribute digunakan untuk menyimpan data seperti nama produk, kode produk, harga, dan stok.

Method digunakan untuk menjalankan fungsi tertentu, seperti menampilkan informasi produk, menghitung subtotal, menambahkan produk, dan memproses pembayaran.

### C. Encapsulation

Encapsulation diterapkan dengan menggunakan atribut private, seperti `__stok`, `__keranjang`, dan `__riwayat`.

Atribut tersebut tidak diakses secara langsung dari luar class, tetapi dikelola melalui method atau property yang telah disediakan.

### D. Inheritance

Inheritance diterapkan melalui class `ProdukMakanan` dan `ProdukMinuman` yang mewarisi class `Produk`.

Dengan demikian, kedua class turunan dapat menggunakan atribut dan method dari class induk serta memiliki implementasi tambahan.

### E. Polymorphism

Polymorphism diterapkan melalui method `tampilkan_info()` yang terdapat pada class induk dan di-override oleh class `ProdukMakanan` serta `ProdukMinuman`.

Method yang sama dapat menghasilkan informasi dengan format berbeda sesuai jenis objek yang digunakan.

## 5. Teknologi yang Digunakan

- Python 3
- Library datetime
- Command Line Interface (CLI)
- Visual Studio Code

## 6. Dokumentasi Tampilan Aplikasi

Bagian ini menampilkan hasil implementasi dan pengujian aplikasi Sistem Kasir Sederhana.

### 6.1 Menu Utama

Menu utama merupakan tampilan awal aplikasi yang menyediakan pilihan fitur. Pengguna dapat memilih menu untuk melihat produk, mengelola keranjang, melakukan pembayaran, melihat riwayat transaksi, atau keluar dari aplikasi.

![Menu Utama](screenshots/01-menu-utama.png)

### 6.2 Daftar Produk

Halaman daftar produk menampilkan informasi produk yang tersedia di toko, meliputi kode produk, nama produk, harga, dan jumlah stok.

Pengguna dapat melihat produk sebelum menentukan barang yang ingin dibeli.

![Daftar Produk](screenshots/02-daftar-produk.png)

### 6.3 Keranjang Belanja

Keranjang belanja digunakan untuk menampung produk yang dipilih oleh pengguna. Setiap produk yang ditambahkan akan memiliki informasi jumlah pembelian dan subtotal harga.

**Dokumentasi Tahap 1**

![Keranjang Belanja Tahap 1](screenshots/03-keranjang-belanja-1.png)

**Dokumentasi Tahap 2**

![Keranjang Belanja Tahap 2](screenshots/03-keranjang-belanja-2.png)

**Dokumentasi Tahap 3**

![Keranjang Belanja Tahap 3](screenshots/03-keranjang-belanja-3.png)

### 6.4 Struk Pembayaran

Setelah pembayaran berhasil, aplikasi menampilkan struk yang berisi rincian transaksi, total belanja, diskon apabila memenuhi ketentuan, jumlah uang yang dibayarkan, serta uang kembalian.

![Struk Pembayaran](screenshots/04-struk-pembayaran.png)

### 6.5 Riwayat Transaksi

Fitur riwayat transaksi digunakan untuk menampilkan daftar transaksi yang telah berhasil dilakukan. Fitur ini membantu pengguna memeriksa transaksi sebelumnya.

![Riwayat Transaksi](screenshots/05-riwayat-transaksi.png)

## 7. Cara Menjalankan Aplikasi

Pastikan Python 3 telah terinstal pada komputer.

1. Clone repository dari GitHub.
2. Buka folder proyek melalui terminal.
3. Jalankan perintah berikut:

```bash
python main.py
```

## 8. Struktur Folder

```text
Tugas-OOP-Muhammad-Owal-Nifka/
|
|-- main.py
|-- README.md
|-- .gitignore
|
|-- screenshots/
    |-- 01-menu-utama.png
    |-- 02-daftar-produk.png
    |-- 03-keranjang-belanja-1.png
    |-- 03-keranjang-belanja-2.png
    |-- 03-keranjang-belanja-3.png
    |-- 04-struk-pembayaran.png
    |-- 05-riwayat-transaksi.png
```

## 9. Kesimpulan

Melalui pengembangan Sistem Kasir Sederhana ini, konsep Object-Oriented Programming dapat diterapkan ke dalam sebuah aplikasi yang memiliki fungsi transaksi penjualan.

Pembuatan aplikasi ini memberikan pemahaman mengenai penggunaan class, object, attribute, method, encapsulation, inheritance, dan polymorphism dalam bahasa pemrograman Python.

---

<p align="center">
  <strong>SISTEM KASIR SEDERHANA</strong><br>
  Praktikum Pemrograman Berorientasi Objek (OOP)<br>
  Muhammad Owal Nifka — 23105111113
</p>
'@ | Set-Content -Path .\README.md -Encoding UTF8
