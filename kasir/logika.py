# Logika yang dipakai halaman web.
# Aturannya sama dengan versi konsol (login.py dan laporan.py).


def cek_login(email, username, password):
    """Mengembalikan 'kepala_toko', 'karyawan', atau None kalau akun tidak cocok."""
    email = email.strip().lower()
    if email.endswith(".admin@gmail.com") and username.endswith(".admin") and password == "123":
        return 'kepala_toko'
    if email.endswith(".karyawan@gmail.com") and username.endswith(".karyawan") and password == "123":
        return 'karyawan'
    return None


def hitung_laporan(purchases):
    """Ringkasan penjualan, atau None kalau belum ada transaksi."""
    if not purchases:
        return None

    jumlah_transaksi = len(purchases)
    total_pendapatan = 0
    terjual = {}   # nama produk -> jumlah terjual

    for t in purchases:
        total_pendapatan += t["total"]
        for item in t["items"]:
            nama = item["nama_barang"]
            terjual[nama] = terjual.get(nama, 0) + item["qty"]

    # cari produk terlaris
    terlaris = ""
    qty_terbanyak = 0
    for nama in terjual:
        if terjual[nama] > qty_terbanyak:
            qty_terbanyak = terjual[nama]
            terlaris = nama

    return {
        "jumlah_transaksi": jumlah_transaksi,
        "total_pendapatan": total_pendapatan,
        "rata_rata": total_pendapatan // jumlah_transaksi,
        "terlaris": terlaris,
        "qty_terlaris": qty_terbanyak,
        "terjual": terjual,
    }
