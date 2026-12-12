def cari_transaksi(purchases, id_dicari): #ini baru draft, ada kemungkinan diganti setelah input selesai
    id_dicari.strip().upper()
    for i,x in enumerate(purchases):
        if x['id'] == id_dicari:
            return i
    return -1

data = [{"id": "TRX001"}, {"id": "TRX002"}, {"id": "TRX003"}]
print(cari_transaksi(data, "TRX002")) # harusnya 1
print(cari_transaksi(data, "TRX009")) 