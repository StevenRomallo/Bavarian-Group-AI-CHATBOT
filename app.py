import streamlit as st
from chatbot.memory import init_memory
from chatbot.ui import (
    show_chat_history,
    add_message
)
from agents.sql_agent import ask_agent

# ==================================
# PAGE
# ==================================
st.set_page_config(
    page_title="Bavarian Group",
    page_icon="🤖"
)

# ==================================
# CUSTOM THEME (Exclusive Bayern Munich Style)
# ==================================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700&family=EB+Garamond:ital,wght@0,400;0,700;1,400&display=swap');

    /* Global Font & Background */
    .stApp {
        background-color: #121212 !important; /* Hitam Doff */
        color: #E5E4E2 !important; /* Silver/Platinum */
        font-family: 'EB Garamond', serif !important;
    }

    [data-testid="stMarkdownContainer"] {
        color: inherit;
        font-family: 'EB Garamond', serif !important;
    }

    /* Reset all base text to Platinum for readability */
    p, span, label, li {
        color: #E5E4E2 !important;
        font-family: 'EB Garamond', serif !important;
    }

    /* Menghilangkan residu putih pada Header & Footer */
    header[data-testid="stHeader"] {
        background-color: #121212 !important;
    }

    footer {
        visibility: hidden;
    }

    /* Sidebar Eksklusif - Navy Gelap */
    [data-testid="stSidebar"] {
        background-color: #000033 !important; /* Navy Gelap */
        border-right: 2px solid #C5A059 !important; /* Gold Soft */
    }

    /* Teks Keranjang, Keranjang Kosong & Info Sidebar agar Gold Soft */
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #C5A059 !important;
    }

    /* Styling Button agar Elegan */
    .stButton>button {
        background-color: #800000 !important; /* Merah Maroon */
        color: #E5E4E2 !important; /* Platinum Text */
        border: 2px solid #C5A059 !important; /* Gold Soft */
        border-radius: 8px;
        font-weight: bold;
        font-family: 'Cinzel', serif !important;
        transition: 0.3s all;
    }

    .stButton>button:hover {
        background-color: #990000 !important; /* Crimson */
        border-color: #ffffff !important;
        color: #ffffff !important;
    }

    /* WhatsApp Style Bubble - Exclusive & Elegant */
    [data-testid="stChatMessage"] {
        background-color: transparent !important;
        padding: 0 !important;
        margin-bottom: 1rem !important;
        display: flex !important;
        width: 100% !important;
    }

    /* Styling isi bubble */
    [data-testid="stChatMessage"] > div:nth-child(2) {
        padding: 1rem 1.5rem !important;
        filter: drop-shadow(4px 4px 8px rgba(0,0,0,0.6)) !important;
        color: #E5E4E2 !important;
        font-family: 'EB Garamond', serif !important;
        max-width: 80% !important;
    }

    /* Karl Heinz (Assistant) Bubbles - DI KIRI */
    [data-testid="stChatMessage"][aria-label="Chat message from assistant"] {
        flex-direction: row !important;
    }
    [data-testid="stChatMessage"][aria-label="Chat message from assistant"] > div:nth-child(2) {
        background-color: #000022 !important;
        border: 1.5px solid #C5A059 !important;
        border-radius: 20px 20px 20px 4px !important;
    }

    /* User Bubbles - DI KANAN */
    [data-testid="stChatMessage"][aria-label="Chat message from user"] {
        flex-direction: row-reverse !important;
    }
    [data-testid="stChatMessage"][aria-label="Chat message from user"] > div:nth-child(2) {
        background-color: #4a0404 !important;
        border: 1.5px solid #E5E4E2 !important;
        border-radius: 20px 20px 4px 20px !important;
        margin-left: auto !important;
    }

    [data-testid="stChatInput"] {
        background-color: transparent !important;
        padding: 1.5rem 0 !important;
    }

    [data-testid="stChatInput"] textarea {
        background-color: #050505 !important;
        color: #E5E4E2 !important;
        border: 1px solid #C5A059 !important;
        border-radius: 25px !important;
        font-family: 'EB Garamond', serif !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.6) !important;
        padding: 14px !important;
        caret-color: #C5A059 !important;
    }

    /* Headings in Gold Soft */
    h1, h2, h3, .gold-text {
        color: #C5A059 !important;
        text-align: center;
        font-weight: bold;
        font-family: 'Cinzel', serif !important;
    }

    /* Elegant Table Styling */
    table {
        width: 100% !important;
        border-collapse: collapse !important;
        margin: 15px 0 !important;
    }
    th {
        background-color: #800000 !important;
        color: #C5A059 !important;
        border: 1px solid #C5A059 !important;
        padding: 10px !important;
        font-family: 'Cinzel', serif !important;
    }
    td {
        border: 1px solid #C5A059 !important;
        padding: 8px !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==================================
# MEMORY & LOGIC
# ==================================
init_memory()
if "cart" not in st.session_state:
    st.session_state.cart = []
if "active_unit" not in st.session_state:
    st.session_state.active_unit = None
if "current_table_data" not in st.session_state:
    st.session_state.current_table_data = None
if "payment_mode" not in st.session_state:
    st.session_state.payment_mode = False

with st.sidebar:
    st.subheader("🛒 Keranjang Belanja")
    if not st.session_state.cart:
        st.write("Keranjang kosong")
    else:
        total_bayar = 0
        # Iterasi item di keranjang dengan tombol hapus
        for i, item in enumerate(st.session_state.cart):
            c1, c2 = st.columns([4, 1])
            c1.write(f"- {item['name']} (Rp{item['price']:,})")
            if c2.button("🗑️", key=f"del_item_{i}"):
                st.session_state.cart.pop(i)
                st.rerun()
            total_bayar += item['price']
        
        st.divider()
        st.markdown(f"### Total: **Rp{total_bayar:,}**")

    if st.button("Pesan Sekarang"):
        if st.session_state.cart:
            st.session_state.payment_mode = True
            st.rerun()
        else:
            st.warning("Keranjang Anda masih kosong. Silakan pilih produk terlebih dahulu.")
    st.divider()
    if st.button("Reset Chat"):
        st.session_state.messages = []
        st.session_state.active_unit = None
        st.session_state.current_table_data = None
        st.rerun()

    st.divider()
    st.subheader("📍 Kontak & Lokasi Unit")
    st.markdown("""
    - **Bavarian Lines**: Jl. Kompany No. 4 (021-555-1001)
    - **Bavarian Label Co**: Jl. Jupp Heynckes No. 7 (021-555-2002)
    - **Bavarian Coffee**: Jl. Arjen Robben No. 10 (021-555-3003)
    - **Bavarian Logistic**: Jl. Gerd Muller No. 9 (021-555-4004)
    - **Bavarian Sport**: Jl. Hansi Flick No. 6 (021-555-5005)
    """)

# Header dengan Foto Kiri & Kanan
head_col1, head_col2, head_col3 = st.columns([1, 3, 1])
with head_col1:
    try: st.image("logo_kiri.png", width=80)
    except: st.write("📸") 
with head_col2:
    st.markdown("<h1 class='gold-text' style='color: #C5A059 !important; margin-bottom: 0;'>Bavarian Group</h1>", unsafe_allow_html=True)
    st.markdown("<p class='gold-text' style='color: #C5A059 !important; text-align: center; font-family: \"Cinzel\", serif;'>Virtual Assistant</p>", unsafe_allow_html=True)
with head_col3:
    try: st.image("logo_kanan.png", width=80)
    except: st.write("📸")
st.divider()

# ==================================
# MAIN CONTENT (Chat vs Payment)
# ==================================
if st.session_state.payment_mode:
    # HALAMAN PEMBAYARAN
    st.markdown("<h2 class='gold-text'>💳 Konfirmasi Pembayaran</h2>", unsafe_allow_html=True)
    st.write("Silakan tinjau pesanan Anda sebelum melakukan pembayaran.")
    
    total_akhir = 0
    for item in st.session_state.cart:
        col_a, col_b = st.columns([3, 1])
        col_a.write(f"**{item['name']}**")
        col_b.write(f"Rp{item['price']:,}")
        total_akhir += item['price']
    
    st.divider()
    st.markdown(f"<h3 style='text-align: right; color: #E5E4E2;'>Total Tagihan: <span style='color: #C5A059;'>Rp{total_akhir:,}</span></h3>", unsafe_allow_html=True)
    
    metode = st.radio(
        "Pilih Metode Pembayaran:",
        ["Transfer Bank BCA", "Mandiri Virtual Account", "E-Wallet (OVO/GoPay)", "Bavarian Exclusive Card"],
        index=0
    )
    
    st.write(f"Lakukan pembayaran sebesar **Rp{total_akhir:,}** melalui **{metode}**.")
    
    c1, c2 = st.columns(2)
    if c1.button("✅ Konfirmasi Bayar Sekarang", use_container_width=True):
        st.balloons()
        st.success("Pembayaran Berhasil Diverifikasi! Pesanan Anda sedang kami proses.")
        st.session_state.cart = []
        st.session_state.payment_mode = False
        st.session_state.current_table_data = None
        st.rerun()
        
    if c2.button("🔙 Kembali ke Chat", use_container_width=True):
        st.session_state.payment_mode = False
        st.rerun()

else:
    # HALAMAN CHAT (Normal)
    show_chat_history()

    # ==================================
    # GREETING & QUICK MENU (Karl Heinz)
    # ==================================
    selected_service = None
    sub_choice = None

    with st.chat_message("assistant", avatar="🤖"):
        if not st.session_state.messages:
            st.markdown("Halo! Saya **Karl Heinz**, asisten virtual <span class='gold-text' style='color: #C5A059 !important; font-family: \"Cinzel\", serif; font-size: inherit;'>Bavarian Group</span>. Ada yang bisa saya bantu? Silakan pilih unit bisnis kami di bawah ini:", unsafe_allow_html=True)
        else:
            st.markdown("Silakan pilih unit bisnis lain jika ingin melihat informasi lainnya:")
        
        service_list = ["Bavarian Lines", "Bavarian Label Co", "Bavarian Coffee", "Bavarian Logistic", "Bavarian Sport"]
        cols = st.columns(len(service_list))
        for i, service in enumerate(service_list):
            if cols[i].button(service, key=f"greet_btn_{i}"):
                selected_service = service
                st.session_state.active_unit = service

        # Filtering sub-menu
        if st.session_state.active_unit:
            filter_map = {
                "Bavarian Lines": ["Jakarta", "Bandung", "Solo", "Jogjakarta", "Surabaya", "Malang", "Bali"],
                "Bavarian Sport": ["Jersey", "Apparel", "Accessories", "Footwear", "Equipment"],
                "Bavarian Coffee": ["Coffee", "Non Coffee", "Signature", "Food", "Snack"],
                "Bavarian Label Co": ["T-Shirt", "Hoodie", "Jacket", "Pants", "Accessories"],
                "Bavarian Logistic": ["Same Day", "Next Day", "Reguler", "Cargo", "Express"]
            }
            
            if st.session_state.active_unit in filter_map:
                st.markdown("---")
                # Peta sapaan per unit bisnis untuk memberikan konteks sebelum filter
                unit_intro_map = {
                    "Bavarian Lines": "### 🚌 Bavarian Lines\n*Siap mengantar Anda sampai tujuan dengan kenyamanan kelas sultan!* **Ke mana tujuan Anda hari ini?**",
                    "Bavarian Sport": "### ⚽ Bavarian Sport\n*Performa juara dimulai dari perlengkapan yang tepat!* **Kategori perlengkapan apa yang Anda cari?**",
                    "Bavarian Coffee": "### ☕ Menu Bavarian Coffee\n*Ini dia, kopi yang bisa bikin Anda melek 5 hari! Dijamin ketagihan!* **Mau pesan minuman atau makanan apa hari ini?**",
                    "Bavarian Logistic": "### 📦 Bavarian Logistics\n*Kirim barang tanpa was-was, cepat sampai tujuan dengan aman!* **Jenis pengiriman apa yang Anda butuhkan?**",
                    "Bavarian Label Co": "### 👕 Bavarian Label Co.\n*Upgrade style Anda dengan koleksi eksklusif dari kami!* **Produk fashion apa yang ingin Anda lihat?**"
                }
                intro_text = unit_intro_map.get(st.session_state.active_unit, f"**📍 {st.session_state.active_unit}:**")
                st.markdown(intro_text)

                opts = filter_map[st.session_state.active_unit]
                sub_cols = st.columns(4)
                for idx, opt in enumerate(opts):
                    if sub_cols[idx % 4].button(opt, key=f"sub_opt_{st.session_state.active_unit}_{opt}"):
                        sub_choice = f"{st.session_state.active_unit} {opt}"

    prompt = st.chat_input("Tanyakan sesuatu...")
    active_prompt = prompt or selected_service or sub_choice

    if active_prompt:
        is_manual = prompt is not None
        
        # Jika ini hanya pemilihan unit bisnis via tombol, hindari pemanggilan agen
        # karena teks sapaan sudah ditampilkan secara interaktif di menu utama
        if selected_service and not is_manual:
            st.rerun()

        if is_manual:
            add_message("user", active_prompt, name="You")
            with st.chat_message("user"):
                st.markdown(active_prompt)

        agent_response = ask_agent(active_prompt, st.session_state.messages[:-1])

        if isinstance(agent_response, dict) and "items" in agent_response:
            st.session_state.current_table_data = agent_response
            if is_manual:
                history_md = f"{agent_response['title']}\n{agent_response['greeting']}\n\n"
                history_md += "| " + " | ".join(agent_response["headers"]) + " |\n"
                history_md += "| " + " | ".join(["---"] * len(agent_response["headers"])) + " |\n"
                for item in agent_response["items"]:
                    row = [str(item.get(h.lower().replace(' ', '_'), '')) for h in agent_response["headers"]]
                    history_md += "| " + " | ".join(row) + " |\n"
                add_message("assistant", history_md, name="Karl Heinz")
            st.rerun()
        else:
            st.session_state.current_table_data = None
            with st.chat_message("assistant", avatar="🤖"):
                st.markdown(agent_response)
            if is_manual:
                add_message("assistant", agent_response, name="Karl Heinz")

    # Tampilkan tabel interaktif
    if st.session_state.current_table_data:
        data = st.session_state.current_table_data
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(data["title"])
            st.markdown(data["greeting"])

            cols_head = st.columns(len(data["headers"]) + 1)
            for i, h in enumerate(data["headers"]):
                cols_head[i].markdown(f"**{h}**")
            cols_head[-1].markdown("**Aksi**")
            for item in data["items"]:
                cols = st.columns(len(data["headers"]) + 1)
                for i, header in enumerate(data["headers"]):
                    val = item.get(header.lower().replace(' ', '_'), '')
                    cols[i].markdown(val, unsafe_allow_html=True)
                if cols[-1].button("🛒 Beli", key=f"buy_{item['id']}"):
                    st.session_state.cart.append({"id": item['id'], "name": item['name'], "price": item['price']})
                    st.toast(f"'{item['name']}' berhasil masuk keranjang!")
                    st.rerun()