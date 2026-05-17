import streamlit as st

st.set_page_config(page_title="Coco - Carnicería & Parrilla", page_icon="🔥", layout="centered")

st.markdown("""
    <style>
        body { background-color: #0A0A0A; }
        .titulo {
            font-size: 60px;
            font-weight: 900;
            color: white;
            text-align: center;
            letter-spacing: 8px;
        }
        .subtitulo {
            font-size: 16px;
            color: #E74C3C;
            text-align: center;
            letter-spacing: 4px;
            margin-bottom: 10px;
        }
        .total-box {
            background-color: #C0392B;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            margin-top: 20px;
        }
        .total-texto {
            font-size: 20px;
            color: white;
            letter-spacing: 3px;
        }
        .total-monto {
            font-size: 48px;
            font-weight: 900;
            color: white;
        }
        .pago-titulo {
            font-size: 24px;
            font-weight: 700;
            color: #E74C3C;
            letter-spacing: 3px;
            text-align: center;
            margin-top: 30px;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="titulo">🔥 COCO 🔥</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitulo">CARNICERÍA & PARRILLA</div>', unsafe_allow_html=True)
st.divider()

st.subheader("📋 Ingresá las cantidades")

col1, col2 = st.columns(2)

with col1:
    bondiola  = st.number_input("🥩 Bondiola (kg) — $12.000/kg",  min_value=0.0, step=0.5)
    pollo     = st.number_input("🍗 Pollo (kg) — $8.500/kg",       min_value=0.0, step=0.5)
    milanesa  = st.number_input("🥩 Milanesa (kg) — $10.000/kg",  min_value=0.0, step=0.5)
    fernet    = st.number_input("🍺 Fernet (u) — $15.000/u",       min_value=0.0, step=1.0)

with col2:
    trozados  = st.number_input("🍖 Trozados (kg) — $5.600/kg",   min_value=0.0, step=0.5)
    costeleta = st.number_input("🥩 Costeleta (kg) — $8.000/kg",  min_value=0.0, step=0.5)
    lechon    = st.number_input("🐷 Lechón (kg) — $25.000/kg",    min_value=0.0, step=0.5)

total = (bondiola  * 12000 +
         pollo     * 8500  +
         milanesa  * 10000 +
         fernet    * 15000 +
         trozados  * 5600  +
         costeleta * 8000  +
         lechon    * 25000)

st.markdown(f"""
    <div class="total-box">
        <div class="total-texto">TOTAL A PAGAR</div>
        <div class="total-monto">$ {total:,.0f}</div>
    </div>
""", unsafe_allow_html=True)

st.divider()

st.markdown('<div class="pago-titulo">💳 MEDIOS DE PAGO</div>', unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns(5)
col1.success("💳 Crédito")
col2.info("🏦 Débito")
col3.warning("📲 Transferencia")
col4.error("💵 Efectivo")
col5.success("📱 QR")

st.divider()
st.markdown("<p style='text-align:center; color:gray;'>Gracias por elegirnos 🔥 Volvé pronto</p>", unsafe_allow_html=True)
