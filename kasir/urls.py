from django.urls import path

from . import views

urlpatterns = [
    path('', views.beranda, name='beranda'),
    path('masuk/', views.masuk, name='login'),
    path('keluar/', views.keluar, name='logout'),
    path('produk/', views.produk, name='produk'),
    path('transaksi/baru/', views.transaksi_baru, name='transaksi_baru'),
    path('transaksi/riwayat/', views.history, name='history'),
    path('transaksi/edit/', views.edit_cari, name='edit_cari'),
    path('transaksi/hapus/', views.hapus_cari, name='hapus_cari'),
    path('transaksi/<str:id_transaksi>/', views.nota, name='nota'),
    path('transaksi/<str:id_transaksi>/edit/', views.edit_form, name='edit_form'),
    path('transaksi/<str:id_transaksi>/hapus/', views.hapus_konfirmasi, name='hapus_konfirmasi'),
    path('laporan/', views.laporan, name='laporan'),
    path('riwayat-akses/', views.riwayat_akses, name='riwayat_akses'),
]