import json
daftar_produk_toko = [
        {
            "id_produk": "CR001",
            "nama_produk": "Croissant",
            "harga": 25000
        },
        {
            "id_produk": "PC002",
            "nama_produk": "Pain au Chocolat",
            "harga": 28000
        },
        {
            "id_produk": "CC003",
            "nama_produk": "Classic Cheesecake",
            "harga": 30000
        },
        {
            "id_produk": "CN004",
            "nama_produk": "Cinnamon Roll",
            "harga": 22000
        },
        {
            "id_produk": "SL005",
            "nama_produk": "Sourdough Loaf",
            "harga": 40000
        },
        {
            "id_produk": "BC006",
            "nama_produk": "Blueberry Cheesecake",
            "harga" : 35000
        },
        {
            "id_produk": "LL007",
            "nama_produk": "Lapis Legit",
            "harga": 110000
        },
        {
            "id_produk" : "CO008",
            "nama_produk": "Chocolate Cheesecake",
            "harga" : 38000
        }
    ]

with open ("daftar_produk_toko.json", mode = "w", encoding = "utf-8") as write_file:
    json.dump(daftar_produk_toko, write_file, indent = 4)
        