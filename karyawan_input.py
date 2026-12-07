# input karyawan
import random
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
    