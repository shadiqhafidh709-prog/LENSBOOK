
import sqlite3

conn = sqlite3.connect("instance/database.db")
cursor = conn.cursor()

# Mengambil semua data pemesanan
cursor.execute("SELECT * FROM bookings")

data = cursor.fetchall()

print("DATA PEMESANAN LENSBOOK:")

for baris in data:
    print(baris)

conn.close()
