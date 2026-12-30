# LensBook - Photography Booking Website

LensBook adalah aplikasi berbasis web untuk pemesanan jasa fotografi yang dibangun menggunakan Python dan Flask. Aplikasi ini dibuat sebagai project perkuliahan untuk mempermudah pelanggan melakukan pemesanan layanan fotografi secara online.

## Fitur Utama

- **Homepage:** Menampilkan informasi dan layanan fotografi.
- **About:** Informasi mengenai LensBook.
- **Pricelist:** Menampilkan pilihan paket dan harga fotografi.
- **Galeri:** Menampilkan hasil fotografi berdasarkan kategori.
- **Pemesanan:** Formulir pemesanan jasa fotografi.
- **Integrasi WhatsApp:** Mengarahkan pelanggan ke WhatsApp setelah melakukan pemesanan.
- **Login Admin:** Halaman khusus untuk administrator.
- **Dashboard Admin:** Menampilkan data dan ringkasan pemesanan.
- **Manajemen Pemesanan:** Melihat detail dan mengubah status pemesanan.
- **Laporan Excel:** Mengekspor data pemesanan ke file Excel.

## Teknologi yang Digunakan

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- OpenPyXL

## Struktur Project

```text
LENSBOOK/
├── .gitignore
├── app.py
├── lihat_database.py
├── requirements.txt
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│   │   ├── keluarga.webp
│   │   ├── personal.webp
│   │   ├── prewedding.webp
│   │   └── wisuda.webp
│   └── js/
│       └── script.js
└── templates/
    ├── about.html
    ├── base.html
    ├── dashboard.html
    ├── detail_pemesanan.html
    ├── galeri.html
    ├── index.html
    ├── login.html
    ├── pemesanan.html
    └── pricelist.html
```

## Cara Menjalankan Project

### 1. Clone Repository

```bash
git clone https://github.com/shadiqhafidh709-prog/LENSBOOK.git
```

### 2. Masuk ke Folder Project

```bash
cd LENSBOOK
```

### 3. Buat Virtual Environment

```bash
python -m venv .venv
```

### 4. Aktifkan Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Jalankan Aplikasi

```bash
python app.py
```

### 7. Buka di Browser

```text
http://127.0.0.1:5000
```

## Database

LensBook menggunakan SQLite sebagai database untuk menyimpan data pemesanan pelanggan.

## Pengembang

**LensBook - Photography Booking Website**

Project Perkuliahan

Dikembangkan menggunakan Python Flask.
