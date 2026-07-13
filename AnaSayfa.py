import streamlit as st

st.header("Ana Sayfa")



import streamlit as st

# Sayfa yapılandırması (Geniş mod ve şık başlık)
st.set_page_config(page_title="Ayberk Oto Galeri & Kiralama", page_icon="🚗", layout="wide")

# Havalı bir başlık ve karşılama
st.title("🚗 Ayberk Oto Galeri & Kiralama Paneli")
st.markdown("### *Geleceğin Sürüş Deneyimi, Güvenilir Hizmetle Buluşuyor.*")

st.divider()

# 1. Adım: Şık bir kapak görseli
# İnternetten kaliteli ve telifsiz bir galeri görseli linki yerleştirdim
st.image(
    "https://images.unsplash.com/photo-1617814076367-b759c7d7e738?auto=format&fit=crop&w=1200&q=80",
    caption="Ayberk Otomotiv Premium Showroom",
    use_container_width=True
)

st.divider()

# 2. Adım: Hızlı Metrikler (İstatistik Kutuları)
st.markdown("### 📊 Genel Durum")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Aktif Filo Gücü", value="120+ Araç", delta="Tüm Sınıflar")
with col2:
    st.metric(label="Minimum Teslim Süresi", value="30 Dakika", delta="Hızlı Teslim")
with col3:
    st.metric(label="Müşteri Memnuniyeti", value="%98.4", delta="+0.2%")
with col4:
    st.metric(label="Destek Hattı", value="7/24 Aktif", delta="Kesintisiz")

st.divider()

# 3. Adım: Nasıl Çalışır / Kılavuz Bölümü
st.markdown("### 🛠️ Sistem Nasıl Kullanılır?")

c1, c2, c3 = st.columns(3)

with c1:
    st.info("💡 **1. Araç Yönetimi (AraçEkle)**\n\nSol menüdeki 'AraçEkle' sekmesinden satışa koymak istedğiniz araçları siteye ekleyebilirsiniz.")

with c2:
    st.success("📂 **2. Canlı Katalog (Katalog)**\n\n'Katalog' sekmesine giderek veritabanında kayıtlı tüm araçları görselleri ve detaylarıyla inceleyebilir, donanım listelerine göz atabilirsiniz.")

with c3:
    st.warning("📝 **3. Sipariş & Talep (Sipariş)**\n\nMüşterileriniz için hızlıca kiralama veya satın alma talepleri oluşturabilir, sipariş bilgilerini güvenle kaydedebilirsiniz.")