import sqlite3
import streamlit as st


conn=sqlite3.connect("arabasiparis.db.sqlite3")   # data base oluşturduk
cursor=conn.cursor()   # py içinde sql kodu yazdırır

# Veritabanını silmeden, mevcut tabloya 'resimurl' sütununu sonradan ekleme komutu:
try:
    cursor.execute("ALTER TABLE arabalar ADD COLUMN resimurl TEXT")
    conn.commit()
except sqlite3.OperationalError:
    # Eğer bu sütun zaten eklenmişse hata vermesini engelliyoruz
    pass

cursor.execute("""
CREATE TABLE IF NOT EXISTS arabalar (
    marka_model TEXT,
    model_yili INTEGER,
    vites TEXT,
    yakit TEXT,
    ozellikler TEXT,
    resimurl TEXT
)
""")


conn.commit()  # işlemi bitirir




               
 
               





st.header("Araç Ekle")

with st.form("arabaekle",clear_on_submit=True):

    marka_model = st.text_input("Araba Marka / Model")


    fiyat = st.number_input("Araç Fiyatı (TL)", min_value=0, step=1000)


    model_yili = st.number_input("Model Yılı", min_value=1990, max_value=2026, value=2020)
    kilometre = st.number_input("Kilometre", min_value=0, step=1000)


    vites = st.selectbox("Vites Tipi", ["Manuel", "Otomatik", "Yarı Otomatik"])


    yakit = st.selectbox("Yakıt Tipi", ["Benzin", "Dizel", "Hibrit", "Elektrik"])


    özellikler = st.multiselect(
        "Araç Donanım Özellikleri",
        ["Sunroof", "Koltuk Isıtma/Soğutma", "Geri Görüş Kamerası", "Hız Sabitleyici", "Deri Koltuk", "Apple CarPlay","Araç içi Ambiyans","PPF Kaplama"]
    )

    resim = st.file_uploader("Araç Ekleyiniz")

    ekle = st.form_submit_button("Araç ekle")


    if ekle:
        özellikler=str(özellikler)
        özellikler=özellikler.replace(" ","")

        st.write(özellikler)


        resimurl="img/"+resim.name
        st.write(resimurl)

        open(resimurl,"wb").write(resim.read())

        cursor.execute(
            "INSERT INTO arabalar VALUES(?, ?, ?, ?, ?,?)",
            (marka_model, model_yili, vites, yakit, özellikler,resimurl))

        conn.commit()

        st.success("Araç Başarıyla Veritabanına Eklendi!")






