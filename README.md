# FutsalPro - Sistem Booking Lapangan Futsal

Aplikasi web booking lapangan futsal berbasis Django dengan tema **Dark Glassmorphism**. Dibangun sebagai tugas UAS Proyek Perangkat Lunak.

---

## Fitur Utama

### Halaman Publik (User)
- **Landing Page** — hero section dengan status lapangan live, fitur unggulan, daftar lapangan, cara booking, testimoni, dan CTA
- **Daftar Lapangan** — lihat semua lapangan beserta foto, harga, kapasitas, dan status ketersediaan
- **Detail Lapangan** — informasi lengkap lapangan dan jadwal yang sudah dipesan
- **Formulir Booking** — booking lapangan dengan validasi lengkap dan kalkulasi harga otomatis
- **Halaman Sukses** — kode booking unik setelah transaksi berhasil
- **Cek Status Booking** — cari dan pantau status booking menggunakan kode unik
- **Tulis Ulasan** — form ulasan yang hanya bisa diakses pelanggan dengan kode booking valid, status Selesai, verifikasi email, dan satu kode hanya bisa digunakan sekali

### Dashboard Admin (Login Required)
- **Dashboard** — statistik real-time: total booking, pendapatan, booking pending, jumlah lapangan, dan grafik booking 7 hari terakhir
- **Kelola Lapangan** — CRUD: tambah, edit, hapus, upload foto, cari lapangan
- **Kelola Booking** — CRUD: tambah, edit status, hapus, filter berdasarkan status dan pencarian
- **Kelola Testimoni** — review ulasan masuk dari pelanggan, aktifkan atau nonaktifkan untuk tampil di website
- **Kelola Galeri** — upload dan kelola foto suasana venue untuk ditampilkan di landing page

---

## Teknologi

| Layer | Teknologi |
|---|---|
| Backend | Django 6.0 (Python) |
| Database | SQLite (development) |
| Frontend | HTML5, CSS3 (Dark Glassmorphism), Vanilla JS |
| Font | Poppins (Google Fonts) |
| Icons | Font Awesome 6 |
| Arsitektur | MVT (Model-View-Template) |

---

## Instalasi dan Menjalankan

### 1. Clone / Download Project

```bash
git clone https://github.com/username/futsalpro.git
cd futsal_booking
```

### 2. Buat Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Migrasi Database

```bash
python manage.py migrate
```

### 5. Seed Data Awal (Opsional tapi Disarankan)

```bash
python manage.py seed_data
```

Perintah ini akan membuat:
- Akun admin: **username=`admin`**, **password=`admin123`**
- 4 lapangan contoh
- 6 testimoni contoh

### 6. Jalankan Server

```bash
python manage.py runserver
```

Buka browser dan akses:

| URL | Keterangan |
|---|---|
| `http://127.0.0.1:8000/` | Halaman publik / Landing Page |
| `http://127.0.0.1:8000/lapangan/` | Daftar lapangan |
| `http://127.0.0.1:8000/booking/` | Form booking |
| `http://127.0.0.1:8000/cek-booking/` | Cek status booking |
| `http://127.0.0.1:8000/ulasan/` | Form tulis ulasan |
| `http://127.0.0.1:8000/admin-panel/login/` | Login admin |
| `http://127.0.0.1:8000/admin-panel/` | Dashboard admin |

---

## Membuat Admin Tambahan (Opsional)

```bash
python manage.py createsuperuser
```

---

## Struktur Folder

```
futsal_booking/
├── booking_app/                   # Aplikasi utama
│   ├── migrations/                # File migrasi database
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py       # Script isi data awal
│   ├── models.py                  # Model: Field, Booking, Testimonial, Gallery
│   ├── views.py                   # View publik dan admin
│   ├── urls.py                    # URL routing
│   ├── forms.py                   # Form Django
│   └── admin.py                   # Registrasi Django Admin
│
├── futsal_booking/                # Konfigurasi project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
│   ├── public/                    # Template halaman publik
│   │   ├── base.html              # Base template publik
│   │   ├── landing.html           # Landing page
│   │   ├── fields.html            # Daftar lapangan
│   │   ├── field_detail.html      # Detail lapangan
│   │   ├── booking_form.html      # Form booking
│   │   ├── booking_success.html   # Halaman sukses booking
│   │   ├── booking_check.html     # Cek status booking
│   │   └── testimonial_form.html  # Form tulis ulasan
│   └── admin_panel/               # Template dashboard admin
│       ├── base.html              # Base template admin
│       ├── login.html             # Halaman login admin
│       ├── dashboard.html         # Dashboard utama
│       ├── field_list.html        # Daftar lapangan
│       ├── field_form.html        # Form tambah/edit lapangan
│       ├── booking_list.html      # Daftar booking
│       ├── booking_form.html      # Form edit booking
│       ├── testimonial_list.html  # Daftar testimoni
│       ├── testimonial_form.html  # Form review testimoni
│       ├── gallery_list.html      # Daftar galeri
│       ├── gallery_form.html      # Form tambah/edit galeri
│       └── confirm_delete.html    # Konfirmasi hapus
│
├── media/                         # Upload foto (dibuat otomatis)
├── manage.py
├── requirements.txt
└── README.md
```

---

## Akun Default

Setelah menjalankan `python manage.py seed_data`:

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `admin123` |
| URL Login | `http://127.0.0.1:8000/admin-panel/login/` |

> Ganti password setelah pertama login: `python manage.py changepassword admin`

---

## Alur Penggunaan

### User
1. Buka landing page, lihat lapangan yang tersedia
2. Klik **Booking Sekarang**, isi formulir lengkap
3. Dapatkan kode booking unik (contoh: BK-0001)
4. Pantau status di halaman **Cek Booking**
5. Setelah status berubah jadi **Selesai**, bisa tulis ulasan di `/ulasan/` menggunakan kode booking dan email yang didaftarkan

### Admin
1. Login di `/admin-panel/login/`
2. Pantau statistik di dashboard
3. Konfirmasi booking masuk di menu **Booking** — ubah status dari Menunggu ke Dikonfirmasi
4. Setelah pelanggan selesai bermain, ubah status ke **Selesai**
5. Review ulasan masuk di menu **Testimoni** — aktifkan yang layak tampil di website
6. Kelola foto venue di menu **Galeri**

---

## Database

Project menggunakan **SQLite** secara default. File tersimpan di `db.sqlite3` di root project.

Untuk production, disarankan menggunakan PostgreSQL dengan mengubah konfigurasi `DATABASES` di `settings.py`.

---

## Lisensi

Proyek ini dibuat untuk keperluan akademis — Tugas UAS Proyek Perangkat Lunak.
