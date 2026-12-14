from datetime import datetime


Akses = {
    'karyawan': 
    ['lihat produk',
    'input transaksi',
    'history transaksi',
    'edit transaksi',
    'keluar'],
    'kepala_toko' : ['lihat produk',
    'input transaksi',
    'history transaksi',
    'edit transaksi',
    'hapus transaksi',
    'laporan',
    'riwayat akses',
    'keluar']
}

def boleh_diakses (role, menu):
    daftar = Akses.get(role, [])
    return menu in daftar