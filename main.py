
# ============================================================
# SISTEM KASIR SEDERHANA
# Praktikum Object Oriented Programming
#
# Nama  : Muhammad Owal Nifka
# NPM   : 23105111113
# Kelas : FTI 5.5
# ============================================================

from datetime import datetime


# ============================================================
# CLASS INDUK: PRODUK
# ============================================================

class Produk:
    def __init__(self, kode, nama, harga, stok):
        self.kode = kode
        self.nama = nama
        self.harga = harga
        self.__stok = stok

    @property
    def stok(self):
        return self.__stok

    def kurangi_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0.")

        if jumlah > self.__stok:
            raise ValueError("Stok tidak mencukupi.")

        self.__stok -= jumlah

    def tampilkan_info(self):
        return (
            f"{self.kode:<8} | {self.nama:<18} | "
            f"Rp{self.harga:>9,.0f} | Stok: {self.stok}"
        )


# ============================================================
# INHERITANCE: PRODUK MAKANAN
# ============================================================

class ProdukMakanan(Produk):
    def __init__(self, kode, nama, harga, stok, kedaluwarsa):
        super().__init__(kode, nama, harga, stok)
        self.kedaluwarsa = kedaluwarsa

    def tampilkan_info(self):
        return (
            f"{super().tampilkan_info()} | "
            f"Makanan | Exp: {self.kedaluwarsa}"
        )


# ============================================================
# INHERITANCE: PRODUK MINUMAN
# ============================================================

class ProdukMinuman(Produk):
    def __init__(self, kode, nama, harga, stok, ukuran):
        super().__init__(kode, nama, harga, stok)
        self.ukuran = ukuran

    def tampilkan_info(self):
        return (
            f"{super().tampilkan_info()} | "
            f"Minuman | Ukuran: {self.ukuran}"
        )


# ============================================================
# CLASS ITEM TRANSAKSI
# ============================================================

class ItemTransaksi:
    def __init__(self, produk, jumlah):
        self.produk = produk
        self.jumlah = jumlah

    def hitung_subtotal(self):
        return self.produk.harga * self.jumlah


# ============================================================
# CLASS KASIR
# ============================================================

class Kasir:
    def __init__(self, nama_kasir):
        self.nama_kasir = nama_kasir
        self.__keranjang = []
        self.__riwayat = []

    def keranjang_kosong(self):
        return len(self.__keranjang) == 0

    def tampilkan_produk(self, daftar_produk):
        print("\n" + "=" * 85)
        print("DAFTAR PRODUK")
        print("=" * 85)

        for produk in daftar_produk:
            print(produk.tampilkan_info())

        print("=" * 85)

    def tambah_keranjang(self, produk, jumlah):
        if jumlah <= 0:
            print("[!] Jumlah harus lebih dari 0.")
            return

        jumlah_sebelumnya = sum(
            item.jumlah
            for item in self.__keranjang
            if item.produk == produk
        )

        if jumlah_sebelumnya + jumlah > produk.stok:
            print("[!] Stok tidak mencukupi.")
            return

        for item in self.__keranjang:
            if item.produk == produk:
                item.jumlah += jumlah
                print("[OK] Jumlah produk diperbarui.")
                return

        self.__keranjang.append(ItemTransaksi(produk, jumlah))
        print(f"[OK] {produk.nama} ditambahkan ke keranjang.")

    def hitung_total(self):
        return sum(
            item.hitung_subtotal()
            for item in self.__keranjang
        )

    def hitung_diskon(self):
        total = self.hitung_total()

        if total >= 500000:
            return total * 0.10
        elif total >= 200000:
            return total * 0.05

        return 0

    def tampilkan_keranjang(self):
        print("\n" + "=" * 65)
        print("KERANJANG BELANJA")
        print("=" * 65)

        if self.keranjang_kosong():
            print("Keranjang masih kosong.")
            return

        for nomor, item in enumerate(self.__keranjang, 1):
            print(
                f"{nomor}. {item.produk.nama:<20} "
                f"x {item.jumlah:<3} "
                f"= Rp{item.hitung_subtotal():,.0f}"
            )

        print("-" * 65)
        print(f"Subtotal : Rp{self.hitung_total():,.0f}")
        print(f"Diskon   : Rp{self.hitung_diskon():,.0f}")
        print(
            f"Total    : Rp"
            f"{self.hitung_total() - self.hitung_diskon():,.0f}"
        )
        print("=" * 65)

    def proses_pembayaran(self, uang):
        if self.keranjang_kosong():
            print("[!] Keranjang kosong.")
            return False

        if uang <= 0:
            print("[!] Nominal pembayaran tidak valid.")
            return False

        subtotal = self.hitung_total()
        diskon = self.hitung_diskon()
        total = subtotal - diskon

        if uang < total:
            print(f"[!] Uang kurang Rp{total - uang:,.0f}")
            return False

        for item in self.__keranjang:
            item.produk.kurangi_stok(item.jumlah)

        transaksi = {
            "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "subtotal": subtotal,
            "diskon": diskon,
            "total": total,
            "uang": uang,
            "kembalian": uang - total,
            "items": [
                {
                    "nama": item.produk.nama,
                    "harga": item.produk.harga,
                    "jumlah": item.jumlah,
                    "subtotal": item.hitung_subtotal()
                }
                for item in self.__keranjang
            ]
        }

        self.__riwayat.append(transaksi)
        self.cetak_struk(transaksi)
        self.__keranjang.clear()

        return True

    def cetak_struk(self, transaksi):
        print("\n")
        print("=" * 55)
        print("                 TOKO OOP MART")
        print("                STRUK PEMBAYARAN")
        print("=" * 55)
        print(f"Kasir   : {self.nama_kasir}")
        print(f"Tanggal : {transaksi['tanggal']}")
        print("-" * 55)

        for item in transaksi["items"]:
            print(item["nama"])
            print(
                f"{item['jumlah']} x Rp{item['harga']:,.0f}"
                f" = Rp{item['subtotal']:,.0f}"
            )

        print("-" * 55)
        print(f"Subtotal     : Rp{transaksi['subtotal']:,.0f}")
        print(f"Diskon       : Rp{transaksi['diskon']:,.0f}")
        print(f"Total Bayar  : Rp{transaksi['total']:,.0f}")
        print(f"Uang Bayar   : Rp{transaksi['uang']:,.0f}")
        print(f"Kembalian    : Rp{transaksi['kembalian']:,.0f}")
        print("=" * 55)
        print("       TERIMA KASIH TELAH BERBELANJA!")
        print("=" * 55)

    def tampilkan_riwayat(self):
        print("\n" + "=" * 65)
        print("RIWAYAT TRANSAKSI")
        print("=" * 65)

        if not self.__riwayat:
            print("Belum ada transaksi.")
            return

        for nomor, transaksi in enumerate(self.__riwayat, 1):
            print(f"\nTransaksi #{nomor}")
            print(f"Tanggal : {transaksi['tanggal']}")
            print(f"Total   : Rp{transaksi['total']:,.0f}")

        print("=" * 65)


# ============================================================
# DATA PRODUK
# ============================================================

def buat_data_produk():
    return [
        ProdukMakanan("M001", "Indomie Goreng", 3500, 100, "31-12-2027"),
        ProdukMakanan("M002", "Roti Cokelat", 8000, 50, "25-12-2026"),
        ProdukMakanan("M003", "Biskuit", 12000, 40, "30-06-2027"),
        ProdukMinuman("D001", "Air Mineral", 4000, 100, "600 ml"),
        ProdukMinuman("D002", "Teh Botol", 5000, 80, "350 ml"),
        ProdukMinuman("D003", "Susu Cokelat", 9000, 60, "250 ml")
    ]


# ============================================================
# PROGRAM UTAMA
# ============================================================

def main():
    daftar_produk = buat_data_produk()
    kasir = Kasir("Muhammad Owal Nifka")

    while True:
        print("\n")
        print("=" * 55)
        print("             SISTEM KASIR SEDERHANA")
        print("=" * 55)
        print("Nama  : Muhammad Owal Nifka")
        print("NPM   : 23105111113")
        print("Kelas : FTI 5.5")
        print("-" * 55)
        print("1. Tampilkan Daftar Produk")
        print("2. Tambah Produk ke Keranjang")
        print("3. Lihat Keranjang")
        print("4. Proses Pembayaran")
        print("5. Riwayat Transaksi")
        print("0. Keluar")
        print("=" * 55)

        pilihan = input("Pilih menu [0-5]: ").strip()

        if pilihan == "1":
            kasir.tampilkan_produk(daftar_produk)

        elif pilihan == "2":
            kasir.tampilkan_produk(daftar_produk)
            kode = input("\nMasukkan kode produk: ").strip().upper()

            produk = next(
                (p for p in daftar_produk if p.kode == kode),
                None
            )

            if produk is None:
                print("[!] Produk tidak ditemukan.")
                continue

            try:
                jumlah = int(input("Jumlah pembelian: "))
                kasir.tambah_keranjang(produk, jumlah)
            except ValueError:
                print("[!] Masukkan angka yang valid.")

        elif pilihan == "3":
            kasir.tampilkan_keranjang()

        elif pilihan == "4":
            if kasir.keranjang_kosong():
                print("[!] Keranjang masih kosong.")
                continue

            kasir.tampilkan_keranjang()

            try:
                uang = int(input("Masukkan uang pembayaran: Rp"))
                kasir.proses_pembayaran(uang)
            except ValueError:
                print("[!] Masukkan nominal berupa angka.")

        elif pilihan == "5":
            kasir.tampilkan_riwayat()

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan program.")
            break

        else:
            print("[!] Pilihan tidak valid.")


if __name__ == "__main__":
    main()
