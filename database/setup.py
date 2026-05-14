import sqlite3
import os

conn = sqlite3.connect(os.path.join(os.path.dirname(__file__), "..", "sample.db"))
cursor = conn.cursor()

# 1. BAVARIAN LINES
cursor.execute("CREATE TABLE IF NOT EXISTS bavarian_lines (id TEXT PRIMARY KEY, nama TEXT, kelas TEXT, rute TEXT, harga INTEGER, kapasitas INTEGER, status TEXT)")
lines_data = [
    ('BL001', 'Bavarian Ekonomi 01', 'Ekonomi', 'Jakarta - Bandung', 120000, 45, 'Aktif'),
    ('BL002', 'Bavarian Ekonomi 02', 'Ekonomi', 'Jakarta - Solo', 220000, 45, 'Aktif'),
    ('BL003', 'Bavarian Ekonomi 03', 'Ekonomi', 'Jakarta - Jogjakarta', 240000, 45, 'Aktif'),
    ('BL004', 'Bavarian Ekonomi 04', 'Ekonomi', 'Jakarta - Malang', 320000, 45, 'Aktif'),
    ('BL005', 'Bavarian Ekonomi 05', 'Ekonomi', 'Jakarta - Surabaya', 300000, 45, 'Aktif'),
    ('BL013', 'Bavarian Bisnis 01', 'Bisnis', 'Jakarta - Bandung', 180000, 40, 'Aktif'),
    ('BL014', 'Bavarian Bisnis 02', 'Bisnis', 'Jakarta - Solo', 320000, 40, 'Aktif'),
    ('BL025', 'Bavarian VVIP 01', 'VVIP', 'Jakarta - Bandung', 280000, 32, 'Aktif'),
    ('BL026', 'Bavarian VVIP 02', 'VVIP', 'Jakarta - Solo', 480000, 32, 'Aktif'),
    ('BL037', 'Bavarian Super VVIP 01', 'Super VVIP', 'Jakarta - Bandung', 420000, 24, 'Aktif'),
    ('BL038', 'Bavarian Super VVIP 02', 'Super VVIP', 'Jakarta - Solo', 700000, 24, 'Aktif'),
    ('BL050', 'Bavarian Legacy 01', 'Eksekutif', 'Jakarta - Surabaya', 450000, 42, 'Aktif')
]
cursor.executemany("INSERT OR REPLACE INTO bavarian_lines VALUES (?,?,?,?,?,?,?)", lines_data)

# 2. BAVARIAN SPORT
cursor.execute("CREATE TABLE IF NOT EXISTS bavarian_sport (id TEXT PRIMARY KEY, produk TEXT, kategori TEXT, harga INTEGER, status TEXT)")
sport_data = [
    ('BS001', 'Bavarian Jersey Pro', 'Jersey', 250000, 'Ready'),
    ('BS002', 'Bavarian Running Tee', 'Apparel', 180000, 'Ready'),
    ('BS003', 'Bavarian Training Shorts', 'Apparel', 150000, 'Ready'),
    ('BS006', 'Bavarian Gym Bag', 'Bag', 300000, 'Ready'),
    ('BS033', 'Bavarian Running Shoes', 'Footwear', 750000, 'Ready'),
    ('BS040', 'Bavarian Sport Duffel', 'Bag', 420000, 'Ready')
]
cursor.executemany("INSERT OR REPLACE INTO bavarian_sport VALUES (?,?,?,?,?)", sport_data)

# 3. BAVARIAN COFFEE
cursor.execute("CREATE TABLE IF NOT EXISTS bavarian_coffee (id TEXT PRIMARY KEY, menu TEXT, kategori TEXT, harga INTEGER, status TEXT)")
coffee_data = [
    ('BC001', 'Espresso', 'Coffee', 22000, 'Available'),
    ('BC002', 'Americano', 'Coffee', 24000, 'Available'),
    ('BC003', 'Cappuccino', 'Coffee', 30000, 'Available'),
    ('BC004', 'Cafe Latte', 'Coffee', 32000, 'Available'),
    ('BC011', 'Kopi Susu Bavarian', 'Signature', 28000, 'Available'),
    ('BC012', 'Palm Sugar Latte', 'Signature', 32000, 'Available'),
    ('BC035', 'Croissant', 'Pastry', 20000, 'Available'),
    ('BC038', 'Beef Burger', 'Food', 45000, 'Available')
]
cursor.executemany("INSERT OR REPLACE INTO bavarian_coffee VALUES (?,?,?,?,?)", coffee_data)

# 4. BAVARIAN LOGISTIC
cursor.execute("CREATE TABLE IF NOT EXISTS bavarian_logistic (id TEXT PRIMARY KEY, layanan TEXT, jenis TEXT, harga_per_kg INTEGER, status TEXT)")
logistic_data = [
    ('BLG001', 'Bavarian Same Day Jakarta', 'Same Day', 15000, 'Aktif'),
    ('BLG005', 'Bavarian Next Day Jakarta', 'Next Day', 12000, 'Aktif'),
    ('BLG009', 'Bavarian Reguler Jakarta', 'Reguler', 9000, 'Aktif'),
    ('BLG013', 'Bavarian Cargo Hemat', 'Cargo', 7000, 'Aktif'),
    ('BLG016', 'Bavarian Instant Delivery', 'Instant', 18000, 'Aktif'),
    ('BLG025', 'Bavarian Frozen Delivery', 'Frozen', 17000, 'Aktif')
]
cursor.executemany("INSERT OR REPLACE INTO bavarian_logistic VALUES (?,?,?,?,?)", logistic_data)

# 5. BAVARIAN LABEL CO
cursor.execute("CREATE TABLE IF NOT EXISTS bavarian_label (id TEXT PRIMARY KEY, produk TEXT, kategori TEXT, harga INTEGER, status TEXT)")
label_data = [
    ('BLC001', 'Bavarian Oversize Tee Black', 'T-Shirt', 165000, 'Ready'),
    ('BLC003', 'Bavarian Hoodie Essential', 'Hoodie', 320000, 'Ready'),
    ('BLC005', 'Bavarian Cargo Pants', 'Pants', 290000, 'Ready'),
    ('BLC006', 'Bavarian Denim Jacket', 'Jacket', 420000, 'Ready'),
    ('BLC009', 'Bavarian Varsity Black', 'Jacket', 450000, 'Ready'),
    ('BLC014', 'Bavarian Tote Bag', 'Bag', 140000, 'Ready')
]
cursor.executemany("INSERT OR REPLACE INTO bavarian_label VALUES (?,?,?,?,?)", label_data)

conn.commit()
conn.close()

print("Database berhasil dibuat!")