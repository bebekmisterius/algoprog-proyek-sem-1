def tampilkan_laporan(app): #stick ke app(di karyawan_input)
    print("LAPORAN PENJUALAN")
    if not app.purchases:
        print("Belum ada transaksi.")
        return

    jumlah_transaksi = len(app.purchases)
    total_pendapatan = 0
    terjual = {}

    for total in app.purchases:
        total_pendapatan += total["total"]
        for item in total["items"]:
            nama = item["nama_barang"]
            terjual[nama] = terjual.get(nama, 0) + item["qty"]

    rata_rata = total_pendapatan // jumlah_transaksi

#cari barang terlaris
    terlaris = ""
    qty_terbanyak = 0
    for nama in terjual:
        if terjual[nama] > qty_terbanyak:
            qty_terbanyak = terjual[nama]
            terlaris = nama

    print(f"Jumlah transaksi      : {jumlah_transaksi}")
    print(f"Total pendapatan      : {app._format_rupiah(total_pendapatan)}")
    print(f"Rata-rata/transaksi   : {app._format_rupiah(rata_rata)}")
    print(f"Produk terlaris       : {terlaris} ({qty_terbanyak} terjual)")

    print("Rincian produk terjual:")
    for nama in terjual:
        print(f"- {nama:<22} {terjual[nama]}")