import streamlit as st
import requests

st.set_page_config(
    page_title="AI Mobile Price Predictor",
    page_icon="📱",
    layout="centered"
)

st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

.title{
    text-align:center;
    color:#2563eb;
    font-size:40px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:gray;
    margin-bottom:25px;
}

.stButton>button{
    background:#2563eb;
    color:white;
    width:100%;
    height:50px;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
}

.result{
    background:#dbeafe;
    padding:20px;
    border-radius:15px;
    text-align:center;
    margin-top:20px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>📱 AI Mobile Price Predictor</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Predict the resale value of your mobile phone using AI</div>", unsafe_allow_html=True)

brand = st.selectbox(
    "Brand",
    ["Apple", "Samsung", "Google"]
)

if brand == "Apple":
    model = st.selectbox(
        "Model",
        ["iPhone 13", "iPhone 14", "iPhone 15", "iPhone 16", "iPhone 17 Pro"]
    )

elif brand == "Samsung":
    model = st.selectbox(
        "Model",
        ["S23", "S24", "S24 Ultra"]
    )

else:
    model = st.selectbox(
        "Model",
        ["Pixel 8", "Pixel 9"]
    )

storage = st.selectbox("Storage (GB)", [64,128,256,512])

ram = st.selectbox("RAM (GB)", [4,6,8,12])

battery = st.slider(
    "Battery Health",
    70,
    100,
    90
)

condition = st.selectbox(
    "Condition",
    ["Excellent","Good","Average","Poor"]
)

pta = st.selectbox(
    "PTA Status",
    ["PTA","Non-PTA"]
)

jb = st.selectbox(
    "Jailbreak",
    ["No","Yes"]
)

if st.button("🚀 Predict Price"):

    payload = {

        "brand": brand,
        "model": model,
        "storage": storage,
        "ram": ram,
        "battery_health": battery,
        "condition": condition,
        "pta_status": pta,
        "jailbreak": jb

    }

    try:

        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        result = response.json()

        price = result["predicted_price"]

        st.markdown(f"""
        <div class='result'>
            <h2>Estimated Price</h2>
            <h1>💰 PKR {price:,.0f}</h1>
        </div>
        """, unsafe_allow_html=True)

    except Exception as e:

        st.error("Cannot connect to FastAPI backend.")
        st.write(e)