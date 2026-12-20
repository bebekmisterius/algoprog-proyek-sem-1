def cari_transaksi(purchases, id_dicari):
    id_dicari = id_dicari.strip().upper()
    for i, x in enumerate(purchases):
        if x['id'] == id_dicari:
            return i
    return -1


def edit_transaksi(app):
    print("EDIT TRANSAKSI")
    id_dicari = input("Masukkan ID transaksi (contoh: TRX001): ")
    i = cari_transaksi(app.purchases, id_dicari)
    if i == -1:
        print("Transaksi tidak ditemukan.")
        return

    transaksi = app.purchases[i]
    app.cetak_nota_pembelian(transaksi)
    print("\nKosongkan (tekan Enter) kalau tidak ingin mengubah.")

    pelanggan = input("Nama pelanggan baru: ").strip()
    if pelanggan:
        transaksi["pelanggan"] = pelanggan

    petugas = input("Karyawan input baru: ").strip()
    if petugas:
        transaksi["petugas"] = petugas

    items = transaksi["items"]
    for nomor, item in enumerate(items, start=1):
        print(f"{nomor}. {item['nama_barang']} ({item['qty']} x {item['harga_satuan']})")

    pilih = input("Nomor barang yang diubah qty-nya: ").strip()
    if pilih.isdigit() and 1 <= int(pilih) <= len(items):
        item = items[int(pilih) - 1]
        item["qty"] = app._input_angka_positif("Qty baru: ")
        item["subtotal"] = item["qty"] * item["harga_satuan"]
        transaksi["total"] = sum(x["subtotal"] for x in items)
    elif pilih != "":
        print("Nomor barang tidak valid, barang tidak diubah.")

    if app._simpan_data():
        print("\nTransaksi berhasil diubah.")
        app.cetak_nota_pembelian(transaksi)
    else:
        print("Gagal menyimpan perubahan ke file.")
