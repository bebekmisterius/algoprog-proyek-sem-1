def login():
    print("\n=== LOGIN ===")

    email = input("Email: ")
    username = input("Username: ")
    password = input("Password: ")

    if email.endswith(".admin@gmail.com") and username.endswith(".admin") and password == "123":
        print("Login berhasil!")
        print("Role: Admin")
        print("Akses: Full Access")

    elif email.endswith(".karyawan@gmail.com") and username.endswith(".karyawan") and password == "123":
        print("Login berhasil!")
        print("Role: Karyawan")
        print("Akses: Login Only")

    else:
        print("Login gagal! Data tidak sesuai.")


def main():
    while True:
        login()

        ulang = input("\nLogin lagi? (y/n): ")

        if ulang.lower() != "y":
            print("Program selesai.")
            break

