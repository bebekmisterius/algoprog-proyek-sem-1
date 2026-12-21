DESCRIPTION:
Ini adalah hasil dari proyek kasir toko kue sederhana kami, nama toko ini kami beri dengan nama 'La Pasticceria'
Ini bisa dijalankan via terminal dan django (web)

NOTES:
cara menjalankan di web, pastikan version Python kalian sudah di version 3.12 keatas. 
cara checknya bisa ke command prompt kemudian ketik 'py --version'
pastikan juga sudah download git di device kalian, kalau belum bisa klik link ini: https://git-scm.com/downloads
check apakah git sudah terinstall di command prompt dengan mengetik 'git --version'

Step-by-step untuk menjalankan code ini di web.
1. WAJIB untuk clone repository ini, caranya bisa ke folder kosong kemudian buka command prompt dan paste ini: git clone https://github.com/bebekmisterius/algoprog-proyek-sem-1.git dan paste: cd algoprog-proyek-sem-1 di command prompt
2. Kemudian karena kita akan menggunakan Django untuk membuat aplikasi web, menyediakan GUI, dan ada server kecilnya, kita perlu menyediakan virtual environment. Di terminal bisa paste ini: python -m venv .venv
3. Lanjut, untuk mengaktifkan virtual environment bisa menggunakan .venv\Scripts\activate untuk Windows, atau kalau pakai macOS/Linux bisa menggunakan source .venv/bin/activate (paste saja ke terminal)
4. Note kalau belum pernah install django, ke terminal kalian terus paste: pip install "django>=6.1". Instal ini butuh waktu yang lumayan 
5. Kalau instal berhasil tanpa kendala, paste python manage.py migrate ke terminal untuk menyiapkan database. 
6. Kalau berhasil tanpa kendala, kita akan jalankan webnya dengan paste python manage.py runserver ke terminal, kemudian buka http://127.0.0.1:8000 di browser kalian (chrome, edge, dll). Selama kalian belum tekan `Ctrl+C` di terminal maka server akan terus jalan dan kalian bisa berinteraksi dengan webnya.


LOGIN:
1. Didalam proyek ini kami menyediakan 2 role, satu adalah role manager dan yang lainnya adalah karyawan biasa
2. Cara login sebagai manager: 
    - Email: 'nama'.admin@gmail.com 
    - Username: 'nama'.admin
    - Password: 123
3. Cara login sebagai karyawan biasa:
    - Email: 'nama'.karyawan@gmail.com
    - Username: 'nama'.karyawan
    - Password: 123

KETERBATASAN:

1. Login masih sederhana dan mudah di attack dengan brute force.
2. Kalau `purchases.json` rusak, data lama bisa tertimpa.

ANGGOTA KELOMPOK (kalau ditemukkan kendala bisa hubungi anggota kelompok): 
1. Abriel Martua Simanjuntak - 3002789670
2. Aqil Ahda Avesena - 3002776213
3. Meylin Tanhar - 3002803252
4. Viona - 3002781775

LINK PENGUMPULAN:
CANVA = https://canva.link/nt4yspff7lv8f8x
FLOWCHART = https://www.figma.com/board/SIR472OXebAY8gMCdcifTZ/Flowchart-login.py---algoprog-proyek-sem-1?node-id=0-1&p=f&t=YxovoBWBQzTIfghg-0
VIDEO = https://drive.google.com/file/d/10Be1yWcML27ESHLtWi2GLKzK_g44jqz2/view?usp=drivesdk
