import json
import os
from datetime import datetime
class KaryawanPembelian:
    def __init__(self, db, purchases, file_purchases="purchases.json", prefix_id="TRX"):
        self.db = db
        self.purchases = purchases
        self.file_purchases = file_purchases
        self.prefix_id = prefix_id

        # Jika purchases tidak dikirim dari luar, muat otomatis dari file JSON
        if purchases is None:
            self.purchases = self._muat_data()
        elif isinstance(purchases, list):
            self.purchases = purchases
        else:
            print("Peringatan: Data purchases tidak valid, menggunakan list kosong.")
            self.purchases = []

    def _muat_data(self):
        """Membaca data pembelian dari file JSON dengan aman."""
        if not os.path.exists(self.file_purchases):
            return []

        try:
            with open(self.file_purchases, "r", encoding="utf-8") as file:
                data = json.load(file)
                if not isinstance(data, list):
                    print("Peringatan: Format JSON harus berupa list. Memulai data baru.")
                    return []
                return data
        except json.JSONDecodeError:
            print(f"Peringatan: File '{self.file_purchases}' rusak atau kosong. Data baru akan dibuat.")
            return []
        except (OSError, PermissionError) as err:
            print(f"Gagal membaca file '{self.file_purchases}': {err}")
            return []
        except Exception as err:
            print(f"Terjadi kesalahan tak terduga saat memuat data: {err}")
            return []

    def _simpan_data(self):
        """Menyimpan seluruh data pembelian ke file JSON dengan aman."""
        temp_file = f"{self.file_purchases}.tmp"
        try:
            folder = os.path.dirname(self.file_purchases)
            if folder:
                os.makedirs(folder, exist_ok=True)

            # Tulis ke file sementara terlebih dahulu agar file utama tetap aman
            with open(temp_file, "w", encoding="utf-8") as file:
                json.dump(self.purchases, file, indent=4, ensure_ascii=False)

            os.replace(temp_file, self.file_purchases)
            return True
        except (OSError, PermissionError) as err:
            print(f"Gagal menyimpan file '{self.file_purchases}': {err}")
        except (TypeError, ValueError) as err:
            print(f"Gagal mengonversi data ke format JSON: {err}")
        except Exception as err:
            print(f"Terjadi kesalahan tak terduga saat menyimpan data: {err}")

        # Bersihkan file sementara jika terjadi kegagalan
        try:
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except OSError:
            pass
        return False

    def _angka_otomatis(self):
        """Membuat ID transaksi berurutan (contoh: TRX001, TRX002, ...)."""
        if not self.purchases:
            return f"{self.prefix_id}001"

        angka_tertinggi = 0
        for pembelian in self.purchases:
            try:
                if not isinstance(pembelian, dict):
                    continue
                id_lama = str(pembelian.get("id", ""))
                if not id_lama.startswith(self.prefix_id):
                    continue
                sisa = id_lama[len(self.prefix_id):]
                if sisa.isdigit():
                    nomor = int(sisa)
                    if nomor > angka_tertinggi:
                        angka_tertinggi = nomor
            except (ValueError, TypeError, AttributeError):
                continue

        return f"{self.prefix_id}{angka_tertinggi + 1:03d}"
 
    def _format_rupiah(nominal):
        """Memformat angka menjadi tampilan Rupiah (contoh: Rp 15.000)."""
        try:
            return f"Rp {int(nominal):,}".replace(",", ".")
        except (ValueError, TypeError):
            return "Rp 0"

    @staticmethod
    def _input_wajib(prompt):
        """Meminta input teks yang tidak boleh kosong."""
        while True:
            nilai = input(prompt).strip()
            if nilai:
                return nilai
            print("Input tidak boleh kosong. Silakan isi kembali.")

    @staticmethod
    def _input_angka_positif(prompt):
        """Meminta input angka bulat lebih dari 0."""
        while True:
            raw = input(prompt).strip()
            try:
                angka = int(raw)
                if angka <= 0:
                    print("Nilai harus lebih dari 0.")
                    continue
                return angka
            except ValueError:
                print("Input harus berupa angka bulat tanpa titik/koma! (contoh: 15000)")

    @staticmethod
    def _input_ya_tidak(prompt):
        """Memastikan pengguna hanya memasukkan 'y' atau 'n'."""
        while True:
            jawaban = input(prompt).strip().lower()
            if jawaban in ("y", "n"):
                return jawaban
            print("Masukkan hanya 'y' (ya) atau 'n' (tidak).")

    def input_pembelian(self, nama_petugas=None):
        """Menjalankan alur input transaksi pembelian baru."""
        try:
            print("\n=== INPUT DATA PEMBELIAN TOKO KUE ===")
            id_transaksi = self._angka_otomatis()
            waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print(f"ID Pembelian   : {id_transaksi}")
            print(f"Tanggal/Waktu  : {waktu_sekarang}")

            if nama_petugas and str(nama_petugas).strip():
                petugas = str(nama_petugas).strip()
                print(f"Karyawan Input : {petugas}")
            else:
                petugas = self._input_wajib("Karyawan Input : ")

            supplier = self._input_wajib("Nama Supplier  : ")
            items = []

            while True:
                print("\n--- Tambah Pesanan (ketik 'batal' untuk berhenti) ---")
                nama_barang = input("Nama Barang    : ").strip()

                if nama_barang.lower() == "batal":
                    break
                if not nama_barang:
                    print("Nama barang tidak boleh kosong.")
                    continue

                qty = self._input_angka_positif("Jumlah (Qty)   : ")
                harga_satuan = self._input_angka_positif("Harga Satuan   : ")

                subtotal = qty * harga_satuan
                items.append({
                    "nama_barang": nama_barang,
                    "qty": qty,
                    "harga_satuan": harga_satuan,
                    "subtotal": subtotal,
                })
                print(f"Subtotal item  : {self._format_rupiah(subtotal)}")

                if self._input_ya_tidak("Tambah barang lagi? (y/n): ") != "y":
                    break

            if not items:
                print("\nTransaksi dibatalkan karena tidak ada barang yang diinput.")
                return None

            total_pembelian = sum(item["subtotal"] for item in items)

            data_pmb = {
                "id": id_transaksi,
                "waktu": waktu_sekarang,
                "petugas": petugas,
                "supplier": supplier,
                "items": items,
                "total": total_pembelian,
            }

            self.purchases.append(data_pmb)
            berhasil_simpan = self._simpan_data()

            if not berhasil_simpan:
                # Kembalikan list memori ke kondisi semula jika gagal menyimpan
                self.purchases.pop()
                print("Transaksi dibatalkan karena data gagal disimpan ke file.")
                return None

            print(f"\nData berhasil disimpan ke '{self.file_purchases}'.")
            self.cetak_nota_pembelian(data_pmb)
            return data_pmb

        except (KeyboardInterrupt, EOFError):
            print("\n\nInput transaksi dibatalkan oleh pengguna.")
            return None
        except Exception as err:
            print(f"\nTerjadi kesalahan saat memproses transaksi: {err}")
            return None

    def cetak_nota_pembelian(self, data_pmb):
        """Menampilkan nota pembelian dengan rapi."""
        if not isinstance(data_pmb, dict):
            print("Data nota tidak valid.")
            return

        try:
            print("\n" + "=" * 60)
            print("                  NOTA PEMBELIAN TOKO KUE")
            print("=" * 60)
            print(f"ID Pembelian   : {data_pmb.get('id', '-')}")
            print(f"Tanggal/Waktu  : {data_pmb.get('waktu', '-')}")
            print(f"Karyawan Input : {data_pmb.get('petugas', '-')}")
            print(f"Nama Supplier  : {data_pmb.get('supplier', '-')}")
            print("-" * 60)

            items = data_pmb.get("items", [])
            if not isinstance(items, list) or not items:
                print("(Tidak ada detail barang)")
            else:
                for item in items:
                    if not isinstance(item, dict):
                        continue
                    nama = str(item.get("nama_barang", "-"))
                    qty = item.get("qty", 0)
                    harga = self._format_rupiah(item.get("harga_satuan", 0))
                    subtotal = self._format_rupiah(item.get("subtotal", 0))
                    print(f"- {nama:<22} {qty} x {harga:<12} = {subtotal}")

            print("-" * 60)
            print(f"TOTAL PEMBELIAN : {self._format_rupiah(data_pmb.get('total', 0))}")
            print("=" * 60)
        except Exception as err:
            print(f"Gagal mencetak nota pembelian: {err}")

    def lihat_riwayat_pembelian(self):
        """Menampilkan seluruh riwayat transaksi yang tersimpan."""
        if not self.purchases:
            print("\nBelum ada data pembelian yang tersimpan.")
            return

        print(f"\n=== RIWAYAT PEMBELIAN ({len(self.purchases)} transaksi) ===")
        for pembelian in self.purchases:
            self.cetak_nota_pembelian(pembelian)


def main():
    app = KaryawanPembelian()

    while True:
        try:
            print("\n=== MENU KARYAWAN PEMBELIAN TOKO KUE ===")
            print("1. Input Pembelian Baru")
            print("2. Lihat Riwayat Pembelian")
            print("3. Keluar")

            pilihan = input("Pilih menu (1-3): ").strip()

            if pilihan == "1":
                app.input_pembelian()
            elif pilihan == "2":
                app.lihat_riwayat_pembelian()
            elif pilihan == "3":
                print("Program selesai. Terima kasih!")
                break
            else:
                print("Pilihan tidak valid. Silakan masukkan angka 1, 2, atau 3.")
        except (KeyboardInterrupt, EOFError):
            print("\nProgram dihentikan oleh pengguna.")
            break
        except Exception as err:
            print(f"Terjadi kesalahan pada menu utama: {err}")

if __name__ == "__main__":
    main()