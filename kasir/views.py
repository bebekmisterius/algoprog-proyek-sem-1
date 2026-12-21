from datetime import datetime
from functools import wraps

from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render

from akses import Akses, boleh_diakses
from edit_transaksi import cari_transaksi
from karyawan_input import KaryawanPembelian
from riwayat import baca_riwayat, catat_riwayat

from .logika import cek_login, hitung_laporan

# kunci menu di akses.py -> (nama di layar, nama url, keterangan)
MENU = {
    "lihat produk": ("Produk", "produk", "Daftar kue dan harganya."),
    "input transaksi": ("Input transaksi", "transaksi_baru", "Catat penjualan baru untuk pelanggan."),
    "history transaksi": ("History transaksi", "history", "Semua transaksi yang pernah dicatat."),
    "edit transaksi": ("Edit transaksi", "edit_cari", "Ubah pelanggan, kasir, atau jumlah pesanan."),
    "hapus transaksi": ("Hapus transaksi", "hapus_cari", "Hapus transaksi yang salah catat."),
    "laporan": ("Laporan", "laporan", "Total penjualan dan kue terlaris."),
    "riwayat akses": ("Riwayat akses", "riwayat_akses", "Siapa saja yang masuk ke sistem."),
}

LABEL_ROLE = {"kepala_toko": "Kepala toko", "karyawan": "Karyawan"}


# ---------- fungsi bantu ----------

def buka_data():
    """Memuat transaksi terbaru dari purchases.json (dipanggil tiap permintaan)."""
    return KaryawanPembelian(None, None)


def siapkan(t):
    """Salinan transaksi dengan field pelanggan terisi (data lama memakai 'supplier')."""
    salinan = dict(t)
    salinan["pelanggan"] = t.get("pelanggan", t.get("supplier", "-"))
    salinan["ringkas"] = ", ".join(f"{i['qty']} {i['nama_barang']}" for i in t.get("items", []))
    return salinan


def konteks(request, **tambahan):
    """Data yang dibutuhkan semua halaman: siapa yang login dan menu miliknya."""
    role = request.session.get("role")
    menu = []
    for kunci in Akses.get(role, []):
        if kunci in MENU:
            label, nama_url, ket = MENU[kunci]
            menu.append({"label": label, "url": nama_url, "ket": ket})
    data = {
        "role": role,
        "label_role": LABEL_ROLE.get(role, ""),
        "username": request.session.get("username", ""),
        "menu": menu,
        "bisa_edit": boleh_diakses(role, "edit transaksi"),
        "bisa_hapus": boleh_diakses(role, "hapus transaksi"),
    }
    data.update(tambahan)
    return data


def wajib_login(view):
    @wraps(view)
    def dalam(request, *args, **kwargs):
        if not request.session.get("role"):
            return redirect("login")
        return view(request, *args, **kwargs)
    return dalam


def wajib_akses(menu):
    """Hanya role yang punya menu ini di akses.py yang boleh membuka halaman."""
    def pembungkus(view):
        @wraps(view)
        def dalam(request, *args, **kwargs):
            role = request.session.get("role")
            if not role:
                return redirect("login")
            if not boleh_diakses(role, menu):
                messages.error(request, "Anda tidak punya akses ke halaman itu.")
                return redirect("beranda")
            return view(request, *args, **kwargs)
        return dalam
    return pembungkus


def ambil_transaksi(app, id_transaksi):
    """Linear search lewat cari_transaksi. Mengembalikan (indeks, transaksi) atau 404."""
    i = cari_transaksi(app.purchases, id_transaksi)
    if i == -1:
        raise Http404("Transaksi tidak ditemukan")
    return i, app.purchases[i]


# ---------- masuk dan keluar ----------

def masuk(request):
    if request.session.get("role"):
        return redirect("beranda")

    email = username = ""
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        role = cek_login(email, username, password)
        catat_riwayat(email, username, role)   # berhasil maupun gagal, tanpa password

        if role:
            request.session["role"] = role
            request.session["username"] = username
            return redirect("beranda")
        messages.error(request, "Email, username, atau password tidak sesuai.")

    return render(request, "kasir/login.html", konteks(request, email=email, username=username))


def keluar(request):
    request.session.flush()
    return redirect("login")


# ---------- halaman utama ----------

@wajib_login
def beranda(request):
    return render(request, "kasir/beranda.html", konteks(request))


@wajib_akses("lihat produk")
def produk(request):
    daftar = buka_data()._muat_produk()
    return render(request, "kasir/produk.html", konteks(request, daftar=daftar))


# ---------- transaksi ----------

@wajib_akses("input transaksi")
def transaksi_baru(request):
    app = buka_data()
    daftar = app._muat_produk()
    diketik = {}      # id produk -> jumlah yang diketik (supaya tidak hilang saat ada error)
    pelanggan = ""

    if request.method == "POST":
        pelanggan = request.POST.get("pelanggan", "").strip()
        items = []
        ada_salah = False

        for p in daftar:
            teks = request.POST.get("qty_" + p["id_produk"], "").strip()
            diketik[p["id_produk"]] = teks
            if teks == "":
                continue
            if not teks.isdigit():
                ada_salah = True
                messages.error(request, f"Jumlah {p['nama_produk']} harus berupa angka bulat.")
                continue
            qty = int(teks)
            if qty == 0:
                continue
            items.append({
                "id_produk": p["id_produk"],
                "nama_barang": p["nama_produk"],
                "qty": qty,
                "harga_satuan": p["harga"],
                "subtotal": qty * p["harga"],
            })

        if not ada_salah and not items:
            messages.error(request, "Isi jumlah minimal satu kue.")
        elif not ada_salah:
            data = {
                "id": app._angka_otomatis(),
                "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "petugas": request.session["username"],
                "pelanggan": pelanggan or "Umum",
                "items": items,
                "total": sum(item["subtotal"] for item in items),
            }
            app.purchases.append(data)
            if app._simpan_data():
                messages.success(request, f"Transaksi {data['id']} tersimpan.")
                return redirect("nota", id_transaksi=data["id"])
            app.purchases.pop()
            messages.error(request, "Transaksi gagal disimpan ke file. Coba lagi.")

    baris = [{"p": p, "qty": diketik.get(p["id_produk"], "")} for p in daftar]
    return render(request, "kasir/transaksi_baru.html",
                  konteks(request, baris=baris, pelanggan=pelanggan, produk_kosong=not daftar))


@wajib_akses("history transaksi")
def history(request):
    app = buka_data()
    daftar = [siapkan(t) for t in reversed(app.purchases)]   # terbaru di atas
    return render(request, "kasir/history.html", konteks(request, daftar=daftar))


@wajib_akses("history transaksi")
def nota(request, id_transaksi):
    app = buka_data()
    i, t = ambil_transaksi(app, id_transaksi)
    return render(request, "kasir/nota.html", konteks(request, t=siapkan(t)))


# ---------- edit ----------

@wajib_akses("edit transaksi")
def edit_cari(request):
    if request.method == "POST":
        id_dicari = request.POST.get("id", "")
        app = buka_data()
        i = cari_transaksi(app.purchases, id_dicari)
        if i == -1:
            messages.error(request, f"Transaksi {id_dicari.strip().upper() or '(kosong)'} tidak ditemukan.")
        else:
            return redirect("edit_form", id_transaksi=app.purchases[i]["id"])
    return render(request, "kasir/cari.html", konteks(
        request, judul="Edit transaksi",
        petunjuk="Masukkan ID transaksi yang ingin diubah, misalnya TRX001.",
        tombol="Cari transaksi"))


@wajib_akses("edit transaksi")
def edit_form(request, id_transaksi):
    app = buka_data()
    i, t = ambil_transaksi(app, id_transaksi)

    if request.method == "POST":
        pelanggan = request.POST.get("pelanggan", "").strip()
        kasir = request.POST.get("petugas", "").strip()
        qty_baru = []
        ada_salah = False

        for n, item in enumerate(t["items"]):
            teks = request.POST.get(f"qty_{n}", "").strip()
            if not teks.isdigit() or int(teks) <= 0:
                ada_salah = True
                messages.error(request, f"Jumlah {item['nama_barang']} harus angka bulat lebih dari 0.")
            else:
                qty_baru.append(int(teks))

        if not ada_salah:
            if pelanggan:
                t["pelanggan"] = pelanggan
            if kasir:
                t["petugas"] = kasir
            for item, qty in zip(t["items"], qty_baru):
                item["qty"] = qty
                item["subtotal"] = qty * item["harga_satuan"]
            t["total"] = sum(item["subtotal"] for item in t["items"])

            if app._simpan_data():
                messages.success(request, f"Transaksi {t['id']} diubah.")
                return redirect("nota", id_transaksi=t["id"])
            messages.error(request, "Perubahan gagal disimpan ke file.")
            app = buka_data()
            i, t = ambil_transaksi(app, id_transaksi)

    return render(request, "kasir/edit_form.html", konteks(request, t=siapkan(t)))


# ---------- hapus ----------

@wajib_akses("hapus transaksi")
def hapus_cari(request):
    if request.method == "POST":
        id_dicari = request.POST.get("id", "")
        app = buka_data()
        i = cari_transaksi(app.purchases, id_dicari)
        if i == -1:
            messages.error(request, f"Transaksi {id_dicari.strip().upper() or '(kosong)'} tidak ditemukan.")
        else:
            return redirect("hapus_konfirmasi", id_transaksi=app.purchases[i]["id"])
    return render(request, "kasir/cari.html", konteks(
        request, judul="Hapus transaksi",
        petunjuk="Masukkan ID transaksi yang ingin dihapus, misalnya TRX001.",
        tombol="Cari transaksi"))


@wajib_akses("hapus transaksi")
def hapus_konfirmasi(request, id_transaksi):
    app = buka_data()
    i, t = ambil_transaksi(app, id_transaksi)

    if request.method == "POST":
        app.purchases.pop(i)
        if app._simpan_data():
            messages.success(request, f"Transaksi {t['id']} dihapus.")
            return redirect("history")
        messages.error(request, "Transaksi gagal dihapus karena file tidak bisa disimpan.")
        return redirect("history")

    return render(request, "kasir/hapus_konfirmasi.html", konteks(request, t=siapkan(t)))


# ---------- laporan dan riwayat akses ----------

@wajib_akses("laporan")
def laporan(request):
    app = buka_data()
    hasil = hitung_laporan(app.purchases)
    rincian = []
    if hasil:
        terbanyak = hasil["qty_terlaris"]
        urut = sorted(hasil["terjual"].items(), key=lambda x: x[1], reverse=True)
        rincian = [{"nama": nama, "qty": qty, "persen": round(qty * 100 / terbanyak)} for nama, qty in urut]
    return render(request, "kasir/laporan.html", konteks(request, hasil=hasil, rincian=rincian))


@wajib_akses("riwayat akses")
def riwayat_akses(request):
    daftar = list(reversed(baca_riwayat()))   # terbaru di atas
    return render(request, "kasir/riwayat.html", konteks(request, daftar=daftar))
