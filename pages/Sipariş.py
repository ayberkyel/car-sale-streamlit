import sqlite3
import streamlit as st
import time

st.header("Araç Sipariş / Talep Formu")

conn = sqlite3.connect("arabasiparis.db.sqlite3")
c = conn.cursor()

c.execute(
    """
    CREATE TABLE IF NOT EXISTS siparisler (
        musteri_isim TEXT,
        telefon TEXT,
        adres TEXT,
        secilen_araba TEXT,
        islem_turu TEXT,
        gun_sayisi INTEGER,
        ekstralar TEXT
    )
"""
)
conn.commit()

# 2. Adım: Veritabanındaki arabaların marka/model isimlerini çekiyoruz
c.execute("SELECT marka_model FROM arabalar")
gelen_arabalar = c.fetchall()

# 3. Adım: Gelen veriyi (tuple listesini) Streamlit'in anlayacağı düz bir listeye çeviriyoruz
araba_listesi = []
for i in gelen_arabalar:
    araba_listesi.append(i[0])

# Ekranda test amaçlı duran st.write satırlarını temiz tutmak için buraya yazmıyoruz.

# 4. Adım: Eğer veritabanında hiç araba yoksa selectbox patlamasın diye önlem alıyoruz
if not araba_listesi:
    araba_listesi = ["Henüz araç eklenmedi"]

# 5. Adım: Form Yapısı ve Dinamik Selectbox
if "form_no" not in st.session_state:
    st.session_state.form_no = 0

with st.form(key=f"araba_siparis_formu_{st.session_state.form_no}"):
    isim = st.text_input("Müşteri Adı Soyadı")
    telefon = st.text_input("Telefon Numarası")
    adres = st.text_area("Teslimat / Fatura Adresi")

    # İŞTE BURASI: Artık araba seçenekleri veritabanından dinamik geliyor!
    araba = st.selectbox("Sipariş Verilecek Araç", araba_listesi)

    islem_turu = st.selectbox("İşlem Türü", ["Satın Al", "Kirala"])
    gun_sayisi = st.number_input(
        "Kaç Günlük Kiralayacaksınız? (Satın alımlarda 0 bırakın)",
        min_value=0,
        max_value=30,
        value=0,
    )
    ekstralar = st.multiselect(
        "Ekstra Talepler",
        ["Ek Sürücü", "Bebek Koltuğu", "Tam Kasko Sigortası", "Navigasyon Cihazı"],
    )

    siparisver = st.form_submit_button("Siparişi Tamamla")

# 6. Adım: Sipariş Başarılı Olduğunda Sipariş Veritabanına Kaydetme
# 6. Adım: Sipariş Başarılı Olduğunda Sipariş Veritabanına Kaydetme
if siparisver:
    if isim.strip() == "" or telefon.strip() == "":
        st.error("Lütfen adınızı ve telefon numaranızı girin!")
    elif araba == "Henüz araç eklenmedi":
        st.error("Sipariş verebilmek için önce sisteme bir araç eklemelisiniz!")
    else:
        ekstralar_metni = ", ".join(ekstralar)

        # Siparişi veritabanına kaydediyoruz
        c.execute(
            "INSERT INTO siparisler VALUES(?, ?, ?, ?, ?, ?, ?)",
            (
                isim,
                telefon,
                adres,
                araba,
                islem_turu,
                gun_sayisi,
                ekstralar_metni,
            ),
        )
        conn.commit()
        conn.close()

        # 2. ADIM: Başarı mesajını ekrana basıyoruz
        st.success(
            f"Sayın {isim}, {araba} için sipariş talebiniz başarıyla veritabanına kaydedilmiştir!"
        )

        # 3. ADIM: Kullanıcı yazıyı okuyabilsin diye 2 saniye bekliyoruz
        time.sleep(2)

        # 4. ADIM: Formu sıfırlamak için sayfayı şimdi yeniliyoruz
        st.session_state.form_no += 1
        st.rerun()

