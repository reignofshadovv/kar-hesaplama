import streamlit as st

# Sayfa Yapılandırması
st.set_page_config(
    page_title="Pazaryeri Kâr & Komisyon Hesaplayıcı",
    page_icon="📊",
    layout="centered"
)

# Özel CSS ile Modern Görünüm ve Kart Tasarımları
st.markdown("""
    <style>
    .main {
        background-color: #F1F5F9;
    }
    .metric-card {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .metric-title {
        font-size: 12px;
        font-weight: bold;
        color: #64748B;
        margin-bottom: 4px;
    }
    .metric-value {
        font-size: 18px;
        font-weight: bold;
        color: #0F172A;
    }
    .net-kar-card {
        background-color: #EA580C;
        border-radius: 10px;
        padding: 12px;
        text-align: center;
        color: white;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .net-kar-title {
        font-size: 12px;
        font-weight: bold;
        margin-bottom: 4px;
    }
    .net-kar-value {
        font-size: 20px;
        font-weight: bold;
    }
    .summary-card {
        background-color: #FEF3C7;
        border: 1px solid #FCD34D;
        border-radius: 10px;
        padding: 14px 20px;
        color: #92400E;
        font-weight: bold;
        display: flex;
        justify-content: space-between;
        margin-top: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# Başlık
st.title("Pazaryeri Kâr & Komisyon Hesaplayıcı")
st.write("---")

# --- GİRDİ FORMU ---
col1, col2, col3 = st.columns(3)

with col1:
    satis = st.number_input("Satış Fiyatı (₺)", min_value=0.0, value=None, step=10.0, placeholder="Örn: 500.00")
    kargo = st.number_input("Kargo Ücreti (₺)", min_value=0.0, value=None, step=5.0, placeholder="Örn: 90.00")

with col2:
    alis = st.number_input("Alış Fiyatı (₺)", min_value=0.0, value=None, step=10.0, placeholder="Örn: 100.00")
    hizmet_bedeli = st.number_input("Hizmet Bedeli (₺)", min_value=0.0, value=None, step=1.0, placeholder="Örn: 13.19")

with col3:
    komisyon_oran = st.number_input("Komisyon (%)", min_value=0.0, max_value=100.0, value=None, step=1.0, placeholder="Örn: 15.00")
    diger_maliyet = st.number_input("Diğer Maliyetler (₺)", min_value=0.0, value=None, step=5.0, placeholder="Örn: 20.00")

st.write("")

# Temizle Butonu Mantığı
if st.button("Temizle", type="secondary"):
    st.rerun()

# --- HESAPLAMA VE SONUÇ PANELİ ---
if satis is not None and alis is not None and komisyon_oran is not None and kargo is not None:
    hizmet = hizmet_bedeli if hizmet_bedeli is not None else 0.0
    diger = diger_maliyet if diger_maliyet is not None else 0.0

    komisyon_tutar = satis * (komisyon_oran / 100)
    stopaj_tutar = satis * 0.01
    toplam_gider = alis + kargo + komisyon_tutar + stopaj_tutar + hizmet + diger
    net_kar = satis - toplam_gider

    kar_orani = (net_kar / satis) * 100 if satis > 0 else 0
    roi = (net_kar / alis) * 100 if alis > 0 else 0

    res = {
        "komisyon": f"{komisyon_tutar:.2f} ₺",
        "stopaj": f"{stopaj_tutar:.2f} ₺",
        "hizmet": f"{hizmet:.2f} ₺",
        "roi": f"%{roi:.2f}",
        "kar_orani": f"%{kar_orani:.2f}",
        "net_kar": f"{net_kar:.2f} ₺",
        "toplam_gider": f"{toplam_gider:.2f} ₺"
    }
else:
    res = {
        "komisyon": "-",
        "stopaj": "-",
        "hizmet": "-",
        "roi": "-",
        "kar_orani": "-",
        "net_kar": "0.00 ₺",
        "toplam_gider": "-"
    }

st.write("---")

# Üst Metrik Kartları ve Net Kâr Kutusu
m_col1, m_col2, m_col3, m_col4, m_col5, m_col6 = st.columns([1, 1, 1, 1, 1, 1.2])

metrics = [
    ("Komisyon Tutarı", res["komisyon"]),
    ("Stopaj (%1)", res["stopaj"]),
    ("Hizmet Bedeli", res["hizmet"]),
    ("ROI", res["roi"]),
    ("Kâr Oranı", res["kar_orani"])
]

cols = [m_col1, m_col2, m_col3, m_col4, m_col5]
for col, (title, val) in zip(cols, metrics):
    with col:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">{title}</div>
                <div class="metric-value">{val}</div>
            </div>
        """, unsafe_allow_html=True)

with m_col6:
    st.markdown(f"""
        <div class="net-kar-card">
            <div class="net-kar-title">NET KÂR</div>
            <div class="net-kar-value">{res['net_kar']}</div>
        </div>
    """, unsafe_allow_html=True)

# Alt Maliyetler Özeti
st.markdown(f"""
    <div class="summary-card">
        <span>Maliyet & Giderler Toplamı (Alış + Kargo + Komisyon + Stopaj + Hizmet Bedeli + Diğer):</span>
        <span>{res['toplam_gider']}</span>
    </div>
""", unsafe_allow_html=True)
