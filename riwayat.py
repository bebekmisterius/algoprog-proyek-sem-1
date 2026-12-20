import json
import os
from datetime import datetime

file_riwayat = "riwayat_login.json"


def baca_riwayat():
    if not os.path.exists(file_riwayat):
        return []
    try:
        with open(file_riwayat, encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError):
        return []
    return data if isinstance(data, list) else []


def catat_riwayat(email, username, role):
    data = baca_riwayat()
    data.append({
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "email": email,
        "username": username,
        "role": role if role else "-",
        "status": "berhasil" if role else "gagal",
    })
    with open(file_riwayat, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def tampilkan_riwayat():
    data = baca_riwayat()
    print("RIWAYAT AKSES")
    if not data:
        print("Belum ada riwayat akses.")
        return

    print(f"{'Waktu':<20} {'Username':<20} {'Role':<12} Status")
    print("-" * 64)
    for read in data:
        print(f"{read['waktu']:<20} {read['username']:<20} {read['role']:<12} {read['status']}")