from riwayat import catat_riwayat
def login():
    print("\n=== LOGIN ===")
    
    while True:
        email = input("Email: ").strip().lower()
        if not email:
            print("Email tidak boleh kosong!")

        elif not email.endswith("@gmail.com"):
            print("Harus di Akhiri @gmail.com")
        else:
            break


    
    username = input("Username: ")
    password = input("Password: ")

    if email.endswith(".admin@gmail.com") and username.endswith(".admin") and password == "123":
        print("Login berhasil!")
        print("Role: Admin")
        print("Akses: Full Access")
        catat_riwayat(email, username, 'kepala_toko')
        return 'kepala_toko'


    elif email.endswith(".karyawan@gmail.com") and username.endswith(".karyawan") and password == "123":
        print("Login berhasil!")
        print("Role: Karyawan")
        print("Akses: Login Only")
        catat_riwayat(email, username, 'karyawan')
        return 'karyawan'

    else:
        print("Login gagal! Data tidak sesuai.")
        catat_riwayat(email, username, None)
        return None


def main():
    while True:
        role = login()

        if role is not None:
            break

        ulang = input("\nLogin lagi? (y/n): ")
        if ulang.lower() != "y":
            print("Program selesai.")
            break


main()

