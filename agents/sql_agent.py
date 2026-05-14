import sqlite3
import os
from utils.config import DB_FILE # Import DB_FILE dari utils.config

def ask_agent(prompt, history=None):
    # Cek apakah file database sudah dibuat
    if not os.path.exists(DB_FILE): # Gunakan DB_FILE untuk pengecekan path
        return "⚠️ Database belum siap. Silakan jalankan 'python database_setup.py' di terminal Anda terlebih dahulu."

    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        prompt_lower = prompt.lower()

        # 1. Pencarian Produk Spesifik untuk memberikan Informasi Deskriptif (Bukan sekadar Tabel)
        tables_info = {
            "bavarian_lines": ("nama", "🚌 **{}** adalah armada bus kelas **{}** untuk rute **{}**. Nikmati perjalanan mewah seharga **Rp{:,}** (Kapasitas: {} kursi). Status: **{}**. Fasilitas: AC, Reclining Seats, & Audio-Visual."),
            "bavarian_sport": ("produk", "⚽ **{}** adalah perlengkapan **{}** premium kami. Dirancang untuk performa maksimal dengan harga **Rp{:,}**. Status: **{}**. Menggunakan teknologi Dri-Fit yang sejuk."),
            "bavarian_coffee": ("menu", "☕ **{}** adalah menu **{}** pilihan di kafe kami. Hanya seharga **Rp{:,}** dan berstatus **{}**. Kami menggunakan biji kopi pilihan dengan opsi level gula (0-100%)."),
            "bavarian_label": ("produk", "👕 **{}** adalah produk **{}** dari Bavarian Label Co. Kualitas jahitan ekspor dengan harga **Rp{:,}**. Status: **{}**. Bahan Cotton Combed 30s yang lembut."),
            "bavarian_logistic": ("layanan", "📦 **{}** adalah layanan pengiriman **{}** andalan kami. Tarif kompetitif **Rp{:,}/kg** dan berstatus **{}**. Pengiriman aman dengan asuransi & real-time tracking.")
        }

        for table, (col, template) in tables_info.items():
            cursor.execute(f"SELECT * FROM {table}")
            rows = cursor.fetchall()
            for row in rows:
                # Kolom indeks 1 biasanya adalah nama produk/layanan
                if row[1].lower() in prompt_lower:
                    if table == "bavarian_lines":
                        return template.format(row[1], row[2], row[3], row[4], row[5], row[6])
                    elif table == "bavarian_sport":
                        return template.format(row[1], row[2], row[3], row[4])
                    elif table == "bavarian_coffee":
                        return template.format(row[1], row[2], row[3], row[4])
                    elif table == "bavarian_label":
                        return template.format(row[1], row[2], row[3], row[4])
                    elif table == "bavarian_logistic":
                        return template.format(row[1], row[2], row[3], row[4])

        # Handle General Info Questions (Alamat/Telepon/Fasilitas/Bahan)
        if "alamat" in prompt_lower or "nomor" in prompt_lower or "telepon" in prompt_lower:
            return """📍 **Informasi Kontak Bavarian Group:**
            - **Lines**: Jl. Kompany No. 4 (021-555-1001)
            - **Label Co**: Jl. Jupp Heynckes No. 7 (021-555-2002)
            - **Coffee**: Jl. Arjen Robben No. 10 (021-555-3003)
            - **Logistic**: Jl. Gerd Muller No. 9 (021-555-4004)
            - **Sport**: Jl. Hansi Flick No. 6 (021-555-5005)"""

        if "sport" in prompt_lower:
            if "bahan" in prompt_lower or "fasilitas" in prompt_lower:
                return "🥇 **Bavarian Sport Info**: Produk kami menggunakan bahan *Dri-Fit Premium* yang sangat breathable dan nyaman untuk olahraga intensitas tinggi."
            
            filters = ["jersey", "apparel", "accessories", "footwear", "equipment"]
            target = next((f for f in filters if f in prompt_lower), None)
            if target:
                cursor.execute("SELECT * FROM bavarian_sport WHERE kategori LIKE ?", (f'%{target}%',))
                data = cursor.fetchall()
                items_list = []
                for item in data:
                    items_list.append({
                        "id": item[0],
                        "produk": item[1],
                        "name": item[1], # Untuk keranjang
                        "kategori": item[2],
                        "harga": f"Rp{item[3]:,}",
                        "price": item[3], # Untuk keranjang
                        "status": item[4]
                    })
                return {
                    "title": f"### ⚽ Bavarian Sport - {target.title()}",
                    "greeting": "*Performa juara dimulai dari perlengkapan yang tepat! Siap cetak gol hari ini?* 🏆",
                    "headers": ["Produk", "Kategori", "Harga", "Status"],
                    "items": items_list
                }
            else:
                return "### ⚽ Bavarian Sport\n*Bavarian Sport menyediakan perlengkapan atletik kelas dunia, mulai dari Jersey Pro hingga Running Shoes berteknologi tinggi. Kami fokus pada durabilitas dan performa atlet.* **Kategori perlengkapan apa yang Anda cari?**"

        elif "lines" in prompt_lower:
            if "fasilitas" in prompt_lower or "bus" in prompt_lower:
                return "🚌 **Bavarian Lines Info**: Seluruh armada kami dilengkapi AC, *Reclining Seats*, USB Charger, dan sistem hiburan audio-visual. Untuk kelas VVIP ke atas tersedia layanan snack & toilet."

            destinations = ["jakarta", "bandung", "solo", "jogjakarta", "surabaya", "malang", "bali"]
            target = next((d for d in destinations if d in prompt_lower), None)
            if target:
                cursor.execute("SELECT id, nama, kelas, rute, harga, status FROM bavarian_lines WHERE rute LIKE ?", (f'%{target}%',))
                data = cursor.fetchall()
                items_list = []
                for item in data:
                    items_list.append({
                        "id": item[0],
                        "armada": item[1],
                        "name": item[1], # Untuk keranjang
                        "kelas": item[2],
                        "rute": item[3],
                        "harga": f"Rp{item[4]:,}",
                        "price": item[4], # Untuk keranjang
                        "status": item[5]
                    })
                return {
                    "title": f"### 🚌 Bavarian Lines - Destinasi {target.title()}",
                    "greeting": "*Siap mengantar Anda sampai tujuan dengan kenyamanan kelas sultan! Pilih rute Anda:* 🗺️",
                    "headers": ["Armada", "Kelas", "Rute", "Harga", "Status"],
                    "items": items_list
                }
            else:
                return "### 🚌 Bavarian Lines\n*Bavarian Lines adalah penyedia transportasi bus premium antarkota dengan armada modern mulai dari kelas Ekonomi hingga Super VVIP. Kami menjamin ketepatan waktu dan kenyamanan sultan.* **Ke mana tujuan Anda hari ini?**"

        elif "logistic" in prompt_lower:
            if "fasilitas" in prompt_lower or "layanan" in prompt_lower:
                return "📦 **Bavarian Logistic Info**: Kami menyediakan asuransi pengiriman, *real-time tracking*, dan layanan jemput paket di tempat tanpa biaya tambahan."

            types = ["same day", "next day", "reguler", "cargo", "express"]
            target = next((t for t in types if t in prompt_lower), None)
            if target:
                cursor.execute("SELECT * FROM bavarian_logistic WHERE jenis LIKE ?", (f'%{target}%',))
                data = cursor.fetchall()
                items_list = []
                for item in data:
                    items_list.append({
                        "id": item[0],
                        "layanan": item[1],
                        "name": item[1], # Untuk keranjang
                        "jenis": item[2],
                        "harga/kg": f"Rp{item[3]:,}",
                        "price": item[3], # Untuk keranjang
                        "status": item[4]
                    })
                return {
                    "title": f"### 📦 Bavarian Logistics - {target.title()}",
                    "greeting": "*Kirim barang tanpa was-was, cepat sampai tujuan dengan aman!* 🚚",
                    "headers": ["Layanan", "Jenis", "Harga/Kg", "Status"],
                    "items": items_list
                }
            else:
                return "### 📦 Bavarian Logistics\n*Bavarian Logistics melayani pengiriman paket dan kargo ke seluruh wilayah dengan sistem tracking real-time dan asuransi penuh. Kami ahli dalam pengiriman Same Day hingga Heavy Cargo.* **Jenis pengiriman apa yang Anda butuhkan?**"

        elif "coffee" in prompt_lower:
            if "gula" in prompt_lower or "sugar" in prompt_lower:
                return "☕ **Bavarian Coffee Info**: Anda dapat menentukan kadar gula sesuai selera: *No Sugar (0%)*, *Less Sugar (25% & 50%)*, atau *Normal (100%)*."
            
            if "fasilitas" in prompt_lower or "kafe" in prompt_lower:
                return "☕ **Bavarian Coffee Info**: Kafe kami dilengkapi dengan High-Speed WiFi, stopkontak di setiap meja, dan area outdoor yang nyaman."

            categories = ["coffee", "non coffee", "signature", "food", "snack"]
            target = next((c for c in categories if c in prompt_lower), None)
            if target:
                cursor.execute("SELECT * FROM bavarian_coffee WHERE kategori LIKE ?", (f'%{target}%',))
                data = cursor.fetchall()
                items_list = []
                for item in data:
                    items_list.append({
                        "id": item[0],
                        "menu": item[1],
                        "name": item[1], # Untuk keranjang
                        "kategori": item[2],
                        "harga": f"Rp{item[3]:,}",
                        "price": item[3], # Untuk keranjang
                        "status": item[4]
                    })
                return {
                    "title": f"### ☕ Bavarian Coffee - {target.title()}",
                    "greeting": "*Ini dia, kopi yang bisa bikin Anda melek 5 hari! Dijamin ketagihan!* ☕⚡",
                    "headers": ["Menu", "Kategori", "Harga", "Status"],
                    "items": items_list
                }
            else:
                return "### ☕ Menu Bavarian Coffee\n*Nikmati seduhan kopi arabika terbaik dan beragam pilihan kuliner lezat di kafe kami. Tempat terbaik untuk bekerja (WFC) atau sekadar bersantai.* **Mau pesan minuman atau makanan apa hari ini?**"

        elif "label" in prompt_lower:
            if "bahan" in prompt_lower or "material" in prompt_lower:
                return "👕 **Bavarian Label Co Info**: Kaos kami menggunakan bahan *Cotton Combed 30s* kualitas ekspor yang lembut dan sejuk. Untuk Hoodie menggunakan *Heavyweight Fleece*."

            categories = ["t-shirt", "hoodie", "jacket", "pants", "accessories"]
            target = next((c for c in categories if c in prompt_lower), None)
            if target:
                cursor.execute("SELECT * FROM bavarian_label WHERE kategori LIKE ?", (f'%{target}%',))
                data = cursor.fetchall()
                items_list = []
                for item in data:
                    items_list.append({
                        "id": item[0],
                        "produk": item[1],
                        "name": item[1], # Untuk keranjang
                        "kategori": item[2],
                        "harga": f"Rp{item[3]:,}",
                        "price": item[3], # Untuk keranjang
                        "status": item[4]
                    })
                return {
                    "title": f"### 👕 Bavarian Label Co. - {target.title()}",
                    "greeting": "*Upgrade style Anda dengan koleksi eksklusif dari kami!* ✨",
                    "headers": ["Produk", "Kategori", "Harga", "Status"],
                    "items": items_list
                }
            else:
                return "### 👕 Bavarian Label Co.\n*Bavarian Label Co menghadirkan fashion streetwear eksklusif dengan material premium Cotton Combed 30s dan Fleece berkualitas ekspor. Style mewah untuk tampilan harian Anda.* **Produk fashion apa yang ingin Anda lihat?**"

    return "Maaf, data tidak ditemukan."