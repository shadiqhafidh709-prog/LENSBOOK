import os
import sqlite3
from datetime import datetime, date
from functools import wraps
from contextlib import contextmanager

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session
)

# ==================================
# 1. KONFIGURASI APLIKASI
# ==================================

app = Flask(__name__, instance_relative_config=True)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "lensbook-secret-key-development"
)

os.makedirs(app.instance_path, exist_ok=True)

DATABASE = os.path.join(app.instance_path, "database.db")

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# ==================================
# 2. KONEKSI DATABASE SQLITE
# ==================================

@contextmanager
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# ==================================
# 3. MEMBUAT TABEL DATABASE
# ==================================

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                email TEXT NOT NULL,
                telepon TEXT NOT NULL,
                jenis_foto TEXT NOT NULL,
                paket TEXT NOT NULL,
                tanggal TEXT NOT NULL,
                jam TEXT NOT NULL,
                lokasi TEXT NOT NULL,
                catatan TEXT,
                status TEXT DEFAULT 'Menunggu',
                created_at TEXT NOT NULL
            )
        """)


# ==================================
# 4. PROTEKSI HALAMAN ADMIN
# ==================================

def admin_required(route):
    @wraps(route)
    def wrapper(*args, **kwargs):
        if not session.get("admin_logged_in"):
            flash("Silakan login sebagai admin terlebih dahulu.", "error")
            return redirect(url_for("login"))

        return route(*args, **kwargs)

    return wrapper


# ==================================
# 5. HALAMAN BERANDA
# ==================================

@app.route("/")
def index():
    return render_template("index.html")


# ==================================
# 6. HALAMAN PEMESANAN
# ==================================

@app.route("/pemesanan", methods=["GET", "POST"])
def pemesanan():

    if request.method == "POST":

        nama = request.form.get("nama", "").strip()
        email = request.form.get("email", "").strip()
        telepon = request.form.get("telepon", "").strip()
        jenis_foto = request.form.get("jenis_foto", "").strip()
        paket = request.form.get("paket", "").strip()
        tanggal = request.form.get("tanggal", "").strip()
        jam = request.form.get("jam", "").strip()
        lokasi = request.form.get("lokasi", "").strip()
        catatan = request.form.get("catatan", "").strip()

        if not all([
            nama, email, telepon, jenis_foto,
            paket, tanggal, jam, lokasi
        ]):
            flash("Semua kolom wajib harus diisi.", "error")
            return redirect(url_for("pemesanan"))

        try:
            jadwal = datetime.strptime(
                f"{tanggal} {jam}", "%Y-%m-%d %H:%M"
            )

            if jadwal <= datetime.now():
                flash("Tanggal dan jam harus di masa depan.", "error")
                return redirect(url_for("pemesanan"))

        except ValueError:
            flash("Format tanggal atau jam tidak valid.", "error")
            return redirect(url_for("pemesanan"))

        with get_db() as conn:

            bentrok = conn.execute("""
                SELECT id FROM bookings
                WHERE tanggal = ?
                AND jam = ?
                AND status != 'Ditolak'
            """, (tanggal, jam)).fetchone()

            if bentrok:
                flash("Jadwal tersebut sudah dipesan.", "error")
                return redirect(url_for("pemesanan"))

            conn.execute("""
                INSERT INTO bookings (
                    nama, email, telepon, jenis_foto,
                    paket, tanggal, jam, lokasi,
                    catatan, status, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                nama, email, telepon, jenis_foto,
                paket, tanggal, jam, lokasi,
                catatan, "Menunggu",
                datetime.now().isoformat(timespec="seconds")
            ))

        flash("Pemesanan berhasil dikirim!", "success")
        return redirect(url_for("index"))

    return render_template(
        "pemesanan.html",
        today=date.today().isoformat()
    )


# ==================================
# 7. LOGIN ADMIN
# ==================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if (
            username == ADMIN_USERNAME
            and password == ADMIN_PASSWORD
        ):
            session["admin_logged_in"] = True
            flash("Login berhasil. Selamat datang!", "success")
            return redirect(url_for("dashboard"))

        flash("Username atau password salah.", "error")

    return render_template("login.html")


# ==================================
# 8. DASHBOARD ADMIN
# ==================================

@app.route("/dashboard")
@admin_required
def dashboard():

    with get_db() as conn:
        bookings = conn.execute("""
            SELECT * FROM bookings
            ORDER BY tanggal DESC, jam DESC
        """).fetchall()

    return render_template(
        "dashboard.html",
        bookings=bookings
    )


# ==================================
# 9. DETAIL PEMESANAN
# ==================================

@app.route("/detail/<int:booking_id>")
@admin_required
def detail_pemesanan(booking_id):

    with get_db() as conn:
        booking = conn.execute("""
            SELECT * FROM bookings WHERE id = ?
        """, (booking_id,)).fetchone()

    if booking is None:
        flash("Data pemesanan tidak ditemukan.", "error")
        return redirect(url_for("dashboard"))

    return render_template(
        "detail_pemesanan.html",
        booking=booking
    )


# ==================================
# 10. MENGUBAH STATUS PESANAN
# ==================================

@app.route("/ubah-status/<int:booking_id>", methods=["POST"])
@admin_required
def ubah_status(booking_id):

    status = request.form.get("status")

    status_valid = [
        "Menunggu",
        "Dikonfirmasi",
        "Ditolak",
        "Selesai"
    ]

    if status not in status_valid:
        flash("Status tidak valid.", "error")
        return redirect(url_for("dashboard"))

    with get_db() as conn:
        conn.execute("""
            UPDATE bookings
            SET status = ?
            WHERE id = ?
        """, (status, booking_id))

    flash("Status pemesanan berhasil diubah.", "success")
    return redirect(url_for("dashboard"))


# ==================================
# 11. MENGHAPUS PEMESANAN
# ==================================

@app.route("/hapus/<int:booking_id>", methods=["POST"])
@admin_required
def hapus_pemesanan(booking_id):

    with get_db() as conn:
        conn.execute("""
            DELETE FROM bookings WHERE id = ?
        """, (booking_id,))

    flash("Pemesanan berhasil dihapus.", "success")
    return redirect(url_for("dashboard"))


# ==================================
# 12. LOGOUT ADMIN
# ==================================

@app.route("/logout")
@admin_required
def logout():

    session.clear()

    flash("Kamu berhasil logout.", "success")
    return redirect(url_for("index"))


# ==================================
# 13. MENJALANKAN APLIKASI
# ==================================

if __name__ == "__main__":
    init_db()

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
