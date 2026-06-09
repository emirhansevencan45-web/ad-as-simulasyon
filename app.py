import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# 1. SAYFA AYARLARI VE MOBİL UYUMLULUK
st.set_page_config(page_title="AD-AS Simülasyonu", layout="centered")

# Sağ üst köşedeki imzanız
st.markdown("""<div style="text-align: right"><i>made by Emran</i></div>""", unsafe_allow_html=True)

st.title("AD-AS Modeli")

# 2. SIFIRLAMA MANTIĞI VE HAFIZA YÖNETİMİ
# Slider'ların ilk değerlerini hafızaya alıyoruz
if 'g_deger' not in st.session_state:
    st.session_state['g_deger'] = 50
if 'maliyet_deger' not in st.session_state:
    st.session_state['maliyet_deger'] = 0

# Sıfırlama Butonu (En üstte yer alıyor)
if st.button("🔄 Ayarları Sıfırla"):
    st.session_state['g_deger'] = 50
    st.session_state['maliyet_deger'] = 0
    st.rerun()

# Kalıcı Bilgi Kutusu
st.info("""
**Kısa Bilgi:** Sliderları hareket ettirerek ekonomideki harcama (AD) ve maliyet (AS) değişimlerinin, 
fiyat düzeyi (P) ve toplam üretim (Y) üzerindeki etkisini anlık gözlemleyebilirsiniz.
""")

# 3. KONTROLLER (Mobilde alt alta, bilgisayarda yan yana görünür)
col1, col2 = st.columns(2)
with col1:
    g = st.slider("Devlet Harcamaları (G)", 0, 100, key='g_deger', 
                  help="Artış, toplam talebi (AD) sağa kaydırarak büyümeyi ve fiyatları artırır.")
with col2:
    cost_shock = st.slider("Üretim Maliyetleri", -50, 50, key='maliyet_deger', 
                               help="Artış, toplam arzı (AS) sola kaydırarak maliyet enflasyonuna yol açar.")

# 4. MATEMATİKSEL HESAPLAMA VE GRAFİK ÇİZİMİ
Y = np.linspace(0, 200, 100)
AD = (150 + g) - Y
AS = Y - (50 + cost_shock)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(Y, AD, label='AD (Toplam Talep)', color='blue', linewidth=2)
ax.plot(Y, AS, label='AS (Toplam Arz)', color='red', linewidth=2)
ax.set_xlim(0, 200); ax.set_ylim(0, 150)
ax.set_xlabel('Reel GSYH'); ax.set_ylabel('Fiyat Düzeyi')
ax.legend(); ax.grid(True, linestyle='--', alpha=0.6)
st.pyplot(fig)

# 5. RENKLİ DURUM VE ANALİZ PANELİ
st.subheader("📊 Analiz")

if g == 50 and cost_shock == 0:
    st.success("✅ **Durum:** Ekonomi temel denge seviyesinde, istikrarlı.")
elif g > 50 and cost_shock <= 0:
    st.info("💡 **Durum:** Talep genişlemesi: Ekonomi büyüyor, fiyatlar yükseliyor.")
elif g < 50 and cost_shock <= 0:
    st.warning("📉 **Durum:** Talep daralması: Harcamalar kısıldı, ekonomi yavaşlıyor.")
elif cost_shock > 0:
    st.error("⚠️ **Durum:** Arz şoku (Maliyet artışı): Üretim düşüyor, enflasyonist baskı var (Stagflasyon).")
elif cost_shock < 0:
    st.success("✅ **Durum:** Arz yönlü refah: Maliyetler düştü, üretim kapasitesi artıyor.")

# 6. KALICI NOTLAR BÖLÜMÜ (Geri eklenen kısım)
st.divider()
st.subheader("📖 Temel Kavramlar")
st.write("""
- **AD (Toplam Talep):** Tüketicilerin, devletin ve firmaların belirli bir fiyat seviyesinde yapmaya istekli olduğu toplam harcama gücüdür.
- **AS (Toplam Arz):** Üreticilerin ve firmaların belirli bir fiyat seviyesinde piyasaya sunmaya hazır oldukları toplam mal ve hizmet kapasitesidir.
""")