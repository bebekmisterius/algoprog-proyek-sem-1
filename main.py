from login import login
from akses import Akses, boleh_diakses
from karyawan_input import KaryawanPembelian

def lihat_produk():
    try:
        with open("daftar_produk_toko.json", encoding="utf-8") as file:
            produk = json.load(file)
    except (OSError, json.JSONDecodeError):
        print("File daftar_produk_toko.json tidak ditemukan atau rusak.")
        return

    print("\n=== DAFTAR PRODUK ===")
    for p in produk:
        harga = f"Rp {p['harga']:,}".replace(",", ".")
        print(f"{p['id_produk']:<7} {p['nama_produk']:<22} {harga}")
        
def main():
    while True:
        role = login()
        if role is not None:
            break

    app = KaryawanPembelian(None, None)
    daftar_menu = Akses[role]

    for nomor, nama in enumerate(daftar_menu, start=1):
        print(f"{nomor}. {nama}")

    while True:
        print("\n=== MENU ===")
        for nomor, nama in enumerate(daftar_menu, start=1):
            print(f"{nomor}. {nama}")

        try:
            pilihan = int(input("Pilih menu: "))
        except ValueError:
            print("Masukkan angka saja!")
            continue

        if pilihan < 1 or pilihan > len(daftar_menu):
            print("Nomor menu tidak tersedia.")
            continue

        menu = daftar_menu[pilihan - 1]

        if not boleh_diakses(role, menu):
            print("Anda tidak punya akses ke menu ini.")
        elif menu == "lihat produk":
            lihat_produk()
        elif menu == "input transaksi":
            app.input_pembelian()
        elif menu == "history transaksi":
            app.lihat_riwayat_pembelian()
        elif menu == "keluar":
            print("Program selesai.")
            break
        else:
            print("Fitur belum tersedia.")