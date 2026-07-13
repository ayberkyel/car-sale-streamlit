import sqlite3
import streamlit as st

st.header("Katalog")
st.divider()


# Veritabanı bağlantısı
conn = sqlite3.connect("arabasiparis.db.sqlite3")
cursor = conn.cursor()

# Verileri çekiyoruz
cursor.execute("SELECT * FROM arabalar")
arabalar = cursor.fetchall()

# DİKKAT: st.write(arabalar) satırını buradaydı, sildik!

# Arabaları tek tek dönüyoruz
for araba in arabalar:
    # HER ARABA İÇİN YENİDEN SÜTUN OLUŞTURULMALI (Döngünün içinde ve girintili)
    col1, col2, col3 = st.columns(3)

    # 1. Sütun: Resim alanı
    with col1:
        resim_url = araba[5]
        if resim_url and resim_url.strip() != "":
            st.image(resim_url, use_container_width=True)
        else:
            st.image("https://via.placeholder.com/300x200.png?text=Arac+Resmi+Yok", use_container_width=True)

    # 2. Sütun: Başlık ve Donanım
    with col2:
        st.subheader(araba[0])  # Marka / Model ismi (Fiat Egea veya Volkswagen)
        st.write(f"**Donanım Özellikleri:** {araba[4]}")

    # 3. Sütun: Teknik Detaylar
    with col3:
        st.write(f"📅 **Model Yılı:** {araba[1]}")
        st.write(f"⚙️ **Vites:** {araba[2]}")
        st.write(f"⛽ **Yakıt:** {araba[3]}")

    # Araba bitti, altına çizgi çekiyoruz (Döngünün içinde ama with bloklarının dışında!)
    st.divider()

# Bağlantıyı kapatıyoruz
conn.close()