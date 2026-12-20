from edit_transaksi import cari_transaksi


def hapus_transaksi(app):
    
    print("HAPUS TRANSAKSI")
    if not app.purchases:
        print("Belum ada transaksi.")
        return

    id_dicari = input("Masukkan ID transaksi (contoh: TRX001): ")
    i = cari_transaksi(app.purchases, id_dicari)
    if i == -1:
        print("Transaksi tidak ditemukan.")
        return

    transaksi = app.purchases[i]
    app.cetak_nota_pembelian(transaksi)

    if app._input_ya_tidak("Yakin ingin menghapus transaksi ini? (y/n): ") != "y":
        print("Penghapusan dibatalkan.")
        return

    app.purchases.pop(i)
    if app._simpan_data():
        print(f"Transaksi {transaksi['id']} berhasil dihapus.")
    else:
        app.purchases.insert(i, transaksi)   
        print("Gagal menyimpan, transaksi tidak jadi dihapus.")  