import json
import os
class Database_Json:
    # membaca(load) dan save list and dictionary python kembali ke file json
    def __init__(self, folder_data="data_bakery"):
        self.folder_data = folder_data
        if not os.path.exists(self.folder_data):
            os.makedirs(self.folder_data)

    def _ambil_path(self, nama_file):
        # menggabung nama folder dan nama file menjadi path lengkap
        return os.path.join(self.folder_data, nama_file)
    
    def memuat_data(self, nama_file, data_default=None):
        # membaca file json dan mengembalikan data sebagai list atau dictionary
        path_file = self._ambil_path(nama_file)
        if not os.path.exists(path_file):
            return data_default
        with open(path_file, 'r') as file:
            return json.load(file)

    def menyimpan_data(self, nama_file, data):
        # menyimpan data (list atau dictionary) ke file json
        path_file = self._ambil_path(nama_file)
        with open(path_file, 'w') as file:
            json.dump(data, file, indent=4)
            # ident 4 buat keliatan rapi dan gampang dibaca

# contoh data awal
def data_awal_user():
    return [
        {
            "username": "admin",
            "password": "admin123",
            "role": "admin"
        },
        {
            "username": "kasir",
            "password": "kasir123",
            "role": "karyawan"
        }
    ]
def data_awal_produk():
    return [
        {
            "id_produk": 1,
            "nama_produk": "Butter Croissant",
            "harga": 25000,
            "stok": 50
        },
        {
            "id_produk": 2,
            "nama_produk": "Pain au Chocolat",
            "harga": 28000,
            "stok": 30
        },
        {
            "id_produk": 3,
            "nama_produk": "Classic Cheesecake",
            "harga": 45000,
            "stok": 20
        },
        {
            "id_produk": 4,
            "nama_produk": "Cinnamon Roll",
            "harga": 22000,
            "stok": 100
        },
        {
            "id_produk": 5,
            "nama_produk": "Sourdough Loaf",
            "harga": 40000,
            "stok": 200
        }
    ]
def data_awal_transaksi():
    return [
        {
        "id": "TRX001",
        "kasir": "kasir",
        "waktu": "2024-06-01 10:00:00",
        "items": [
            {
                "id_produk": 1,
                "nama_produk": "Butter Croissant",
                "harga": 25000,
                "jumlah": 2
            },
            {
                "id_produk": 3,
                "nama_produk": "Classic Cheesecake",
                "harga": 45000,
                "jumlah": 1
            }
        ],
        "total": 95000
        }
    ]