import json
import os
from datetime import datetime
# input karyawan
class KaryawanPembelian():
    def __init__(self, db, purchases, file_purchases="purchases.json", prefix_id="TRX"):
        self.db = db
        self.purchases = purchases
        self.file_purchases = file_purchases
        self.prefix_id = prefix_id
    
    def _angka_otomatis(self):
        if not self.purchases:
            return f"{self.prefix_id}001"
        angka_tertinggi = 0
        for pembelian in self.purchases:
            nomor=int(pembelian["id"].replace(self.prefix_id, ""))
            if nomor > angka_tertinggi:
                angka_tertinggi = nomor
        return f"{self.prefix_id}{angka_tertinggi + 1:03d}"

    def input_pembelian(self, nama_petugas=None):
        print("\n=== INPUT DATA PEMBELIAN TOKO KUE ===")
        id_transaksi = self._angka_otomatis()
        waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"ID Pembelian   : {id_transaksi}")
        print(f"Tanggal/Waktu  : {waktu_sekarang}")

        if nama_petugas:
            petugas = nama_petugas
            print(f"Karyawan Input : {petugas}")
        else:
            petugas = input("Karyawan Input : ").strip()

        supplier = input("Nama Customer  : ").strip()
        items = []

        while True:
            print("\n--- Tambah Pesanan ---")
            nama_barang = input("Nama Barang    : ").strip()
            if not nama_barang:
                print("Nama barang tidak boleh kosong.")
                continue

            try:
                qty = int(input("Jumlah (Qty)   : "))
                harga_satuan = int(input("Harga Satuan   : "))
                if qty <= 0 or harga_satuan <= 0:
                    print("Jumlah dan harga satuan harus lebih dari 0.")
                    continue
            except ValueError:
                print("Input jumlah dan harga harus berupa angka bulat!")
                continue

            subtotal = qty * harga_satuan
            items.append({
                "nama_barang": nama_barang,
                "qty": qty,
                "harga_satuan": harga_satuan,
                "subtotal": subtotal,
            })
            print(f"Subtotal item  : Rp {subtotal:,}")

            lanjut = input("Tambah barang lagi? (y/n): ").strip().lower()
            if lanjut != "y":
                break

        if not items:
            print("Transaksi dibatalkan karena tidak ada barang yang diinput.")
            return None

        total_pembelian = sum(item["subtotal"] for item in items)

        data_pmb = {
            "id": id_transaksi,
            "waktu": waktu_sekarang,
            "petugas": petugas,
            "supplier": supplier,
            "items": items,
            "total": total_pembelian,
        }

        self.purchases.append(data_pmb)
        self._simpan_data()
        self.cetak_nota_pembelian(data_pmb)
        return data_pmb

    def cetak_nota_pembelian(self, data_pmb):
        print("\n" + "=" * 56)
        print("                 NOTA PEMBELIAN TOKO KUE")
        print("=" * 56)
        print(f"ID Pembelian   : {data_pmb['id']}")
        print(f"Tanggal/Waktu  : {data_pmb['waktu']}")
        print(f"Karyawan Input : {data_pmb['petugas']}")
        print(f"Nama Supplier  : {data_pmb['supplier']}")
        print("-" * 56)

        # Loop untuk menampilkan setiap barang di dalam List 'items'
        for item in data_pmb["items"]:
            print(
                f"- {item['nama_barang']:<25} {item['qty']} x Rp {item['harga_satuan']:,} "
                f"= Rp {item['subtotal']:,}"
            )

        print("-" * 56)
        print(f"TOTAL PEMBELIAN : Rp {data_pmb['total']:,}")
        print("=" * 56)
# belum selesai
    
