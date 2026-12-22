@'
# SISTEM KASIR SEDERHANA

Aplikasi kasir berbasis Command Line Interface (CLI) menggunakan Python dengan menerapkan konsep Object-Oriented Programming (OOP).

## Identitas Mahasiswa

| Keterangan | Detail |
|---|---|
| Nama | Muhammad Owal Nifka |
| NPM | 23105111113 |
| Kelas | FTI 5.5 |
| Mata Kuliah | Pemrograman Berorientasi Objek (OOP) |
| Bahasa Pemrograman | Python |

## Deskripsi

Sistem Kasir Sederhana merupakan aplikasi untuk mengelola transaksi penjualan produk. Aplikasi menyediakan fitur daftar produk, keranjang belanja, pembayaran, perhitungan diskon, pencetakan struk, dan riwayat transaksi.

## Fitur Aplikasi

1. Menampilkan daftar produk makanan dan minuman.
2. Menambahkan produk ke keranjang belanja.
3. Mengatur jumlah produk yang dibeli.
4. Menghitung subtotal dan total belanja.
5. Memberikan diskon berdasarkan total pembelian.
6. Memproses pembayaran dan menghitung uang kembalian.
7. Menampilkan struk pembayaran.
8. Menyimpan dan menampilkan riwayat transaksi.
9. Mengelola stok produk setelah transaksi berhasil.

## Penerapan Konsep OOP

| Konsep | Implementasi |
|---|---|
| Class dan Object | Class Produk, ProdukMakanan, ProdukMinuman, ItemTransaksi, dan Kasir. |
| Attribute dan Method | Menyimpan data produk serta menyediakan fungsi pengelolaan transaksi. |
| Encapsulation | Menggunakan atribut private seperti __stok, __keranjang, dan __riwayat. |
| Inheritance | ProdukMakanan dan ProdukMinuman mewarisi class Produk. |
| Polymorphism | Method tampilkan_info() memiliki implementasi berbeda pada class turunan. |

## Teknologi

- Python 3
- Library datetime
- Command Line Interface (CLI)

## Cara Menjalankan

Pastikan Python sudah terinstal di komputer.

Jalankan perintah berikut melalui terminal:

```bash
python main.py