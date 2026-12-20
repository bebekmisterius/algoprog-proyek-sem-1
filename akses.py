from datetime import datetime


Akses = {
    'karyawan': 
    ['lihat produk',
    'input transaksi',
    'history transaksi',
    'keluar'],

    'kepala_toko' : 
    ['lihat produk',
    'input transaksi',
    'history transaksi',
    'edit transaksi',
    'hapus transaksi',
    'laporan',
    'riwayat akses',
    'keluar']
}



def boleh_diakses (role, menu):
    daftar_menu = Akses.get(role, [])
    return menu in daftar_menu

def history (role, ):
    pass