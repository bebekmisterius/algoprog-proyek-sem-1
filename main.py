from login import login
from akses import Akses, boleh_diakses
from karyawan_input import KaryawanPembelian
import json
from edit_transaksi import edit_transaksi
from hapus_transaksi import hapus_transaksi
from laporan import tampilkan_laporan
from riwayat import tampilkan_riwayat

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

    while True:
        print("MENU")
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
        elif menu == "edit transaksi":
            edit_transaksi(app)
        elif menu == "history transaksi":
            app.lihat_riwayat_pembelian()
        elif menu == "laporan":
            tampilkan_laporan(app)
        elif menu == "riwayat akses":
            tampilkan_riwayat()
        elif menu == "hapus transaksi":
            hapus_transaksi(app)
        elif menu == "keluar":
            print("Program selesai.")
            break

        else:
            print("Fitur belum tersedia.")
if __name__ == "__main__":
    main()