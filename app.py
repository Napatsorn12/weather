import streamlit as st
import pandas as pd
from scipy.io import arff
from sklearn.linear_model import LinearRegression
import plotly.graph_objects as go
import base64
import streamlit.components.v1 as components

st.set_page_config(page_title="Weather Linear Regression", layout="wide")

st.markdown("""
<style>
/* ซ่อนเมนูหลักของ Streamlit */
#MainMenu {visibility: hidden;}

/* ซ่อนปุ่มพับ/กาง Sidebar ไม่ให้กดปิดได้ */
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    display: none !important;
}

/* ลดระยะห่างด้านบนของ Sidebar */
[data-testid="stSidebar"] > div:first-child {
    padding-top: 0rem !important; /* ปรับลด-เพิ่ม ตัวเลขตรงนี้ได้ตามต้องการ (เช่น 0rem หรือ 1rem ถ้าอยากให้ชิดกว่านี้) */
}
</style>
""", unsafe_allow_html=True)

# ---------- LOAD DATA ----------
@st.cache_data
def load_data():
    path = "resources/weather.numeric.arff"
    data, meta = arff.loadarff(path)
    df = pd.DataFrame(data)

    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].str.decode("utf-8")

    return df


df = load_data()

# ---------- MODEL ----------
X = df[["humidity"]].values
y = df["temperature"].values

model = LinearRegression()
model.fit(X, y)

y_pred = model.predict(X)

# ---------- SESSION ----------
if "selected_day" not in st.session_state:
    st.session_state.selected_day = 0

row = df.iloc[st.session_state.selected_day]

# ---------- IMAGE ----------
if row["outlook"] == "sunny":
    img_path = "resources/sunny.jpg"
elif row["outlook"] == "overcast":
    img_path = "resources/overcast.jpg"
elif row["outlook"] == "rainy":
    img_path = "resources/rainy.jpg"
else:
    img_path = "resources/sunny.jpg"


def get_base64(img):
    with open(img, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()


bg_image = get_base64(img_path)

# ---------- STYLE ----------
st.markdown(
    f"""
<style>

.main-card{{
background-image:url("data:image/jpg;base64,{bg_image}");
background-size:cover;
background-position:center;
padding:12.5px;
border-radius:20px;
text-align:center;
box-shadow:0 10px 25px rgba(0,0,0,0.2);
max-width:520px;
color:black;
transition: all 0.25s ease;
}}

.main-card:hover{{
transform: translateY(-8px) scale(1.03);
box-shadow:0 18px 35px rgba(0,0,0,0.3);
}}

.inner-box{{
border:6px solid white;
border-radius:25px;
padding:2.5px;
width:65%;
margin:auto;
background:rgba(255,255,255,0.85);

color:#5c6bc0;  
}}

.summary-item{{
background:#f5f5f5;
border-radius:12px;
padding:12px;
text-align:center;
font-size:18px;
margin-bottom:8px;
border:1px solid #ddd;
}}

</style>
""",
    unsafe_allow_html=True,)

# ------- พื้นหลัง ---------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        180deg,
        #e3f2fd 0%,   /* ฟ้าอ่อน */
        #fff9c4 55%,  /* เหลืองนวล */
        #ffe0b2 100%  /* ส้มพาสเทล */
    );
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<style>
.ios-title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    padding: 12px 24px;
    border-radius: 18px;
    display: inline-block;

    /* gradient text */
    background: linear-gradient(135deg, #ff8a65, #ffd54f, #64b5f6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;

    /* glass effect */
    backdrop-filter: blur(10px);
    
    /* soft shadow */
    text-shadow: 0 4px 12px rgba(0,0,0,0.08);

    letter-spacing: 0.5px;
}

/* จัดให้อยู่กลาง */
.title-container {
    text-align: center;
    margin-bottom: 5px;
}
</style>

<div class="title-container">
    <div class="ios-title">
        🌤 The Weather Equation
    </div>
</div>
""", unsafe_allow_html=True)

# ---------- CLOUD + STAR ----------
components.html("""
<style>
.cloud-divider {
    position: relative;
    height: 60px;
    overflow: hidden;
    margin-bottom: 2.5px;
}

/* ☁️ Cloud */
.cloud {
    position: absolute;
    top: 5px;
    font-size: 28px;
    animation: moveCloud 12s linear infinite;
    opacity: 0.8;
}

/* ⭐ Star */
.star {
    position: absolute;
    font-size: 11px;
    opacity: 0.9;
    animation: moveCloud linear infinite;
}

/* Clouds */
.cloud:nth-child(1) { top: 5px; animation-duration: 12s; }
.cloud:nth-child(2) { top: 18px; font-size: 22px; animation-duration: 18s; }
.cloud:nth-child(3) { top: 0px; font-size: 26px; animation-duration: 22s; }
.cloud:nth-child(4) { top: 10px; font-size: 24px; animation-duration: 25s; }
.cloud:nth-child(5) { top: 3px; font-size: 26px; animation-duration: 29s; }

/* Stars (กระจาย) */
.star:nth-child(6)  { top: 8px;  left: 12%; animation-duration: 16s; font-size: 10px; }
.star:nth-child(7)  { top: 22px; left: 28%; animation-duration: 20s; font-size: 12px; }
.star:nth-child(8)  { top: 4px;  left: 46%; animation-duration: 18s; font-size: 9px; }
.star:nth-child(9)  { top: 26px; left: 63%; animation-duration: 22s; font-size: 11px; }
.star:nth-child(10) { top: 12px; left: 82%; animation-duration: 19s; font-size: 10px; }

@keyframes moveCloud {
    0% { left: -15%; }
    100% { left: 110%; }
}
</style>

<div class="cloud-divider">
    <!-- Clouds -->
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>
    <div class="cloud">☁️</div>

    <!-- Stars -->
    <div class="star">⭐</div>
    <div class="star">⭐</div>
    <div class="star">⭐</div>
    <div class="star">⭐</div>
    <div class="star">⭐</div>
</div>
""", height=80)

# ---------- TABS ----------
tab0, tab2 = st.tabs(
    [
        "✨ Dashboard",
        "🧩 Cost Function",
    ]
)

# ======================================================
# DASHBOARD
# ======================================================
with tab0:

    st.markdown("""
    <style>

    /* กล่องหลัก */
    div[data-testid="stPlotlyChart"] {
        background: rgba(255,255,255,0.5);
        padding: 15px;
        margin-bottom: 20px;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);

        overflow: hidden;
        clip-path: inset(0 round 20px);  
    }

    /* layer plotly ทั้งหมด */
    div[data-testid="stPlotlyChart"] .js-plotly-plot,
    div[data-testid="stPlotlyChart"] .plot-container,
    div[data-testid="stPlotlyChart"] .svg-container,
    div[data-testid="stPlotlyChart"] .main-svg {
        border-radius: 20px !important;
        overflow: hidden !important;
        clip-path: inset(0 round 20px);  
    }

    /* กัน background โผล่ */
    div[data-testid="stPlotlyChart"] * {
        background: transparent !important;
    }

    </style>
    """, unsafe_allow_html=True)

    weather_icon = {
        "sunny": "☀️",
        "overcast": "⛅",
        "rainy": "🌧️",
    }

    row = df.iloc[st.session_state.selected_day]

    avg_temp = df["temperature"].mean()
    avg_humidity = df["humidity"].mean()

    play_yes = df[df["play"] == "yes"].shape[0]
    play_no = df[df["play"] == "no"].shape[0]

    # ---------- METRICS ----------
    st.markdown("""
    <style>

    div[data-testid="stMetric"] {
        background: white;
        border-radius: 15px;
        padding: 15px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        transition: all 0.25s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-6px) scale(1.03);
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }

    /* เจาะ label ให้ลึกขึ้น */
    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] div,
    div[data-testid="stMetric"] span {
        color: #5c6bc0 !important;
        font-weight: 600 !important;
    }

    /* ตัวเลข */
    div[data-testid="stMetricValue"] {
        color: #ff8a65 !important;
        font-weight: 700;
    }

    </style>
    """, unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("🌡️ Avg Temp", f"{avg_temp:.1f}°F")
    m2.metric("💧 Humidity", f"{avg_humidity:.1f}%")
    m3.metric("🏃 Suitable Day", play_yes)
    m4.metric("🌧️ Rainy Day", play_no)

    st.markdown("---")

    # ---------- TOP SECTION ----------
    left, right = st.columns([3, 2])

    # ---------- WEATHER CARD ----------
    with left:

        icon = weather_icon.get(row["outlook"], "☀️")

        st.markdown(
            f"""
        <div class="main-card">
            <div class="inner-box">
                <h1 style="font-size:45px">{icon} {row['temperature']}°F</h1>
                <h3>Humidity {row['humidity']}%</h3>
                <p>Outlook: {row['outlook']}</p>
            </div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    # ---------- WEATHER SUMMARY ----------
    with right:

        st.markdown("""
        <style>

        .summary-title {
            font-size: 20px;
            font-weight: 600;
            color: #5c6bc0;
            margin-bottom: 8px;
            margin-left: 2px;
            letter-spacing: 0.3px;
        }

        /* ปุ่มปกติให้เป็นสีขาว */
        div[data-testid="stButton"] > button {
            background: #ffffff !important;
            color: #333333 !important;
            border: 1px solid #e0e0e0 !important;
        }

        /* hover */
        div[data-testid="stButton"] > button:hover {
            background: #f5f5f5 !important;
            border: 1px solid #cccccc !important;
        }

        /* ปุ่มที่ถูกเลือก */
        .selected-btn {
            background: linear-gradient(135deg, #ffd54f, #ffb300);
            color: black;
            padding: 10px;
            border-radius: 10px;
            text-align: center;
            font-weight: bold;
            box-shadow: 0 4px 10px rgba(255,165,0,0.4);
            margin-bottom: 6px;
        }

        </style>
        """, unsafe_allow_html=True)

        st.markdown('<div class="summary-title">Weather Summary</div>', unsafe_allow_html=True)

        summary_box = st.container(height=170)

        with summary_box:

            for i in range(len(df)):

                icon = weather_icon.get(df.iloc[i]["outlook"], "☀️")
                temp = df.iloc[i]["temperature"]

                if i == st.session_state.selected_day:
                    st.markdown(
                        f"""<div class="selected-btn">{icon} {temp}°F</div>""",
                        unsafe_allow_html=True
                    )

                else:
                    if st.button(
                        f"{icon} {temp}°F",
                        key=f"day{i}",
                        use_container_width=True,
                    ):
                        st.session_state.selected_day = i
                        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------- GRAPH (SCATTER + REGRESSION) ---------
    selected_index = st.session_state.selected_day

    colors = ['rgba(79,172,254,0.6)'] * len(df)
    sizes = [15] * len(df)

    colors[selected_index] = 'rgb(255, 165, 0)'
    sizes[selected_index] = 25

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df['humidity'],
        y=df['temperature'],
        mode='markers',
        marker=dict(
            size=sizes,
            color=colors,
            line=dict(width=2, color='white')
        ),
        customdata=df[['outlook']],
        hovertemplate=(
            "<b>📍 Weather Info</b><br><br>"
            "🌤️ Outlook: %{customdata[0]}<br>"
            "💧 Humidity: %{x}%<br>"
            "🌡️ Temperature: %{y} °F<extra></extra>"
        ),
        hoverlabel=dict(
            bgcolor="white",
            font_size=14,
            bordercolor="orange"
        ),
        name='Weather Data'
    ))

    sort_idx = df['humidity'].argsort()

    fig.add_trace(go.Scatter(
        x=df['humidity'].iloc[sort_idx],
        y=y_pred[sort_idx],
        mode='lines',
        name='Linear Regression',
        line=dict(color='#4facfe', width=4),
        hoverinfo='skip'
    ))

    fig.update_layout(
        title=dict(
            text="""
            <span style="
                font-size:20px;
                font-weight:600;
                color:#5c6bc0;
                letter-spacing:0.5px;
            ">
                Temp & Humidity
            </span>
            """,
            x=0.5,
            xanchor="center",
            y=0.9
        ),
        xaxis=dict(
            title="Humidity (%)",
            range=[df['humidity'].min() - 5, df['humidity'].max() + 5],
            gridcolor='rgba(79,172,254,0.4)',
            zeroline=True,
            zerolinecolor='rgba(79,172,254,0.6)'
        ),
        yaxis=dict(
            title="Temperature (°F)",
            range=[65, 95],
            tickmode="linear",
            tick0=65,
            dtick=5,
            gridcolor='rgba(79,172,254,0.4)',
            zeroline=True,
            zerolinecolor='rgba(79,172,254,0.6)'
        ),
        height=320,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(255,255,255,0)',
        hovermode="closest",
        legend=dict(
            orientation="v",
            yanchor="top",
            y=1.20,
            xanchor="left",
            x=0.,
            bgcolor="rgba(255,255,255,0.5)",
            bordercolor="rgba(0,0,0,0.1)",
            borderwidth=1
        ),
        margin=dict(
            l=10,
            r=10,
            t=70,
            b=90
        )
    )

    st.plotly_chart(fig, use_container_width=True)

#------- คำนวน -------

with tab2:

    import plotly.graph_objects as go
    import streamlit as st
    import pandas as pd
    

    # ---------- STYLE ----------
    st.markdown("""
    <style>
    
    .input-title {
        font-size: 16px;
        font-weight: 500;
        color: #000000;
        margin-bottom: 10px;
        text-align: left;
    }
    
    /* label สีฟ้า */
    .custom-label {
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 6px;
        color: #5c6bc0 !important;
    }

    /* text input font สีฟ้า */
    div[data-testid="stTextInput"] input {
        color: #5c6bc0 !important;
        font-size: 18px !important;
        text-align: center;
    }

    /* ไม่กระทบ style อื่น */
    div[data-testid="stTextInput"] label {
        display: none !important;
    }

    .custom-label {
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 6px;
        color: #444;
    }

    div[data-testid="stTextInput"] {
        width: 100% !important;
    }

    div[data-testid="stTextInput"] > div {
        width: 100% !important;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"],
    div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
        height: 60px !important;
        border-radius: 12px !important;
        background-color: #ffffff !important;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"] {
        border: 2px solid #e0e0e0 !important;
    }

    div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
        border: 2px solid #5c6bc0 !important;
        box-shadow: 0 0 8px rgba(92,107,192,0.3) !important;
    }

    div[data-testid="stTextInput"] input {
        width: 100% !important;
        color: #000000 !important;
        font-size: 18px !important;
        text-align: center;
        height: 100% !important;
        background-color: #ffffff !important;
        border: none !important;
    }

    div[data-testid="stTextInput"] input:focus {
        outline: none !important;
    }

    div[data-testid="stTextInput"] label {
        display: none !important;
    }

    div.stButton > button {
        border-radius: 12px;
        background: linear-gradient(135deg, #5c6bc0, #7e57c2);
        color: white;
        font-weight: 600;
        padding: 12px 20px;
        border: none;
        transition: all 0.25s ease;
    }

    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(92,107,192,0.4);
    }

    /*ปรับสีลูกศรด้านหน้าจางลง */
    div[data-testid="stExpander"] summary svg {
        fill: #9e9e9e !important;
        color: #9e9e9e !important;
        opacity: 1.0; 
    }

    /*ปรับไอคอนจางลง*/
    div[data-testid="stExpander"] summary span {
        opacity: 0.8 !important;
    }
    
    /* กรณีใช้คำสั่งเจาะจงที่ตัวสรุปทั้งหมด */
    div[data-testid="stExpander"] summary {
        color: #9e9e9e !important;
    }

    

    </style>
    """, unsafe_allow_html=True)

    # ---------- SESSION TABLE ----------
    if "history" not in st.session_state:
        st.session_state.history = []

    st.markdown("""
    <style>
    .title-gray {
        color: #9e9e9e;
        font-size: 16px;
        font-weight: 500;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

    # ---------- TITLE ----------
    st.markdown('<div class="title-gray">Enter values and click Predict</div>', unsafe_allow_html=True)

    # ---------- INPUT ----------
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="custom-label">💧 Humidity (%)</div>', unsafe_allow_html=True)
        humidity_text = st.text_input("", "", key="humidity_input_tab2")

    with col2:
        st.markdown('<div class="custom-label">🌡️ Actual Temp (°F)</div>', unsafe_allow_html=True)
        temp_text = st.text_input("", "", key="temp_input_tab2")

    # ---------- BUTTON ----------
    
    btn_left, btn_mid, btn_right = st.columns([2, 1, 2])
    with btn_mid:
        predict_button = st.button("Predict", use_container_width=True, key="predict_btn_tab2")

    # ---------- RESULT ----------
    user_humidity = None
    user_actual_temp = None

    if predict_button:
        try:
            user_humidity = float(humidity_text)
            user_actual_temp = float(temp_text)

            predicted_temp = model.predict([[user_humidity]])[0]
            cost_value = (user_actual_temp - predicted_temp) ** 2

            st.success("Prediction Completed!")

            col1, col2, col3 = st.columns(3)

            col1.metric("Predicted", f"{predicted_temp:.2f} °F")
            col2.metric("Actual", f"{user_actual_temp:.2f} °F")
            col3.metric("Cost Function", f"{cost_value:.4f}")

            with st.expander("ℹ️ Show Calculation Formula"):
                        st.markdown(f"""
                        <div style="background-color: white; padding: 20px; border-radius: 10px; color: #333333; border: 1px solid #ddd;">
                            <h3 style="color: #5c6bc0; margin-top: 0;">Prediction Formula</h3>
                            <p>Predicted Temperature is calculated using:</p>
                            <div style="background-color: #f8f9fa; padding: 10px; border-radius: 5px; font-family: monospace; margin-bottom: 10px; border: 1px solid #eee;">
                                Predicted Temp = w * Humidity + b
                            </div>
                            <p><b>Where:</b></p>
                            <ul>
                                <li>w = weight (slope) learned from the model</li>
                                <li>b = bias (intercept)</li>
                            </ul>
                            <hr style="border: 0; border-top: 1px solid #eee; margin: 20px 0;">
                            <h3 style="color: #5c6bc0;">Cost Function</h3>
                            <p><b>Cost Function</b> is a measure of how wrong the model is in terms of its ability to estimate the relationship between X and y. 
                            A lower cost means a more accurate prediction.</p>
                            <div style="background-color: #f8f9fa; padding: 10px; border-radius: 5px; font-family: monospace; border: 1px solid #eee;">
                                Cost Function = (Actual Temp - Predicted Temp)^2
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

            st.session_state.history.append({
                "Humidity": user_humidity,
                "Actual Temp": user_actual_temp,
                "Predicted Temp": round(predicted_temp, 2),
                "Cost Function": round(cost_value, 4)
            })

        except:
            st.error("Please enter valid numbers")

    st.markdown("---")

#--------- GRAPH------------

    # --- ส่วนที่ 1: จัดการเก็บประวัติจุดที่กรอก ---
    if 'history_points' not in st.session_state:
        st.session_state.history_points = []

    if user_humidity is not None and user_actual_temp is not None:
        new_point = {'x': user_humidity, 'y': user_actual_temp}
        if new_point not in st.session_state.history_points:
            st.session_state.history_points.append(new_point)

    # --- ส่วนที่ 2: วาดกราฟ ---
    colors = ['rgba(79,172,254,0.6)'] * len(df)
    sizes = [15] * len(df)

    fig = go.Figure()

    # ข้อมูล 14 รายการ
    fig.add_trace(go.Scatter(
        x=df['humidity'],
        y=df['temperature'],
        mode='markers',
        marker=dict(
            size=sizes,
            color=colors,
            line=dict(width=2, color='white')
        ),
        customdata=df[['outlook']],
        hovertemplate=(
            "<b>📍 Weather Info</b><br><br>"
            "🌤️ Outlook: %{customdata[0]}<br>"
            "💧 Humidity: %{x}%<br>"
            "🌡️ Temperature: %{y} °F<extra></extra>"
        ),
        name='Weather Data'
    ))

    sort_idx = df['humidity'].argsort()

    # เส้นตรงสีน้ำเงิน
    fig.add_trace(go.Scatter(
        x=df['humidity'].iloc[sort_idx],
        y=y_pred[sort_idx],
        mode='lines',
        name='Linear Regression',
        line=dict(color='#4facfe', width=4),
        hoverinfo='skip'
    ))

    #------- จุดที่กรอกข้อมูล
    if st.session_state.history_points:

    #------- ถ้ามีจุดเก่า
        if len(st.session_state.history_points) > 1:
            old_x = [p['x'] for p in st.session_state.history_points[:-1]]
            old_y = [p['y'] for p in st.session_state.history_points[:-1]]

            fig.add_trace(go.Scatter(
                x=old_x,
                y=old_y,
                mode='markers',
                marker=dict(
                    size=18,
                    color='rgba(255, 0, 0, 0.3)',  # สีแดงอ่อน
                    line=dict(width=2, color='white')
                ),
                name='Previous Inputs',
                hovertemplate=(
                    "<b>📍 Previous Input</b><br><br>"
                    "💧 Humidity: %{x}%<br>"
                    "🌡️ Temperature: %{y} °F<extra></extra>"
                )
            ))

    #------ จุดล่าสุด 
        latest_point = st.session_state.history_points[-1]
        fig.add_trace(go.Scatter(
            x=[latest_point['x']],
            y=[latest_point['y']],
            mode='markers',
            marker=dict(
                size=18,
                color='red',  # สีแดงเข้ม
                line=dict(width=2, color='white')
            ),
            name='Latest Input',
            hovertemplate=(
                "<b>📍 Latest Input</b><br><br>"
                "💧 Humidity: %{x}%<br>"
                "🌡️ Temperature: %{y} °F<extra></extra>"
            )
        ))

# --- ส่วนที่ปรับแต่ง Layout เพื่อให้มีเส้นตาราง ---
    fig.update_layout(
        title=dict(
            text="""
            <span style="
                font-size:20px;
                font-weight:600;
                color:#5c6bc0;
            ">
                Temp & Humidity
            </span>
            """,
            x=0.5,
            xanchor='center',
            yanchor='top',
            y=0.97  
        ),
        margin=dict(t=80),
        xaxis=dict(
            title="Humidity (%)",
            showgrid=True,
            gridcolor='#E5E5E5',
            showline=True,
            linecolor='#E5E5E5',
            mirror=True,
            dtick=5,
            range=[60, 100]
        ),
        yaxis=dict(
            title='Temperature (°F)',
            showgrid=True,
            gridcolor='#E5E5E5',
            showline=True,
            linecolor='#E5E5E5',
            mirror=True,
            dtick=5
        ),
        
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5
        ),
        height=400,
        plot_bgcolor='white',
        paper_bgcolor='rgba(255,255,255,0)',
    )

    st.plotly_chart(fig, use_container_width=True)

# ------TABLE

    st.markdown("""
        <style>
        /* ลบระยะห่างด้านล่างของปุ่มแบบโปร่งใส (tertiary) */
        button[kind="tertiary"] {
            margin-bottom: -15px; /* ค่าติดลบคือการดึงปุ่มลงมาหาตาราง ปรับตัวเลขได้ตามชอบ */
        }
        /* บังคับให้เนื้อหาในคอลัมน์ขวาชิดขวาสุด */
        div[data-testid="stColumn"]:nth-child(2) {
            display: flex;
            justify-content: flex-end;
        }
        
        </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([9.5, 0.5], vertical_alignment="bottom") 
    
    with col1:
        st.markdown(f"""
            <h3 style="color: #5c6bc0; margin-bottom: 0;">
                Prediction History
            </h3>
        """, unsafe_allow_html=True)
        
    with col2:
        if len(st.session_state.history) > 0:
            if st.button("🗑️", help="Clear History", type="tertiary"):
                st.session_state.history = []
                st.session_state.history_points = [] 
                st.rerun()

    if len(st.session_state.history) > 0:
        history_df = pd.DataFrame(st.session_state.history)
        st.dataframe(history_df, use_container_width=True, hide_index=True)
    else:
        st.info("No data yet. Please enter humidity to see predictions.")

#------ ข้อมูลโครงงาน

with st.sidebar:

    st.markdown("""
    <h2 style="
        font-size: 28px;
        font-weight: 700;
        margin-bottom: 10px;
    ">
    Project Information
    </h2>
    """, unsafe_allow_html=True)

    st.info("**Subject:** Business Intelligent System")

    st.write("**Instructor:**")

    col_left, col_mid, col_right = st.columns([1,2,1])

    with col_mid:
        try:
            st.image("resources/member0.png", use_container_width=True)
        except:
            st.markdown("<h1 style='text-align:center'></h1>", unsafe_allow_html=True)

    st.markdown(
        """
        <p style='
            text-align:center;
            font-weight:bold;
            font-size: 18px;
            margin-top: 5px;
        '>
        Asst.Prof.Dr.Uraiwan Inyaem
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

#---- ชื่อกลุ่ม------
    st.markdown("### 📄 Group Members")
    
    st.markdown("""
    <style>
    .member-img {
        width: 100%;
        height: 100px; 
        object-fit: cover; 
        border-radius: 10px; 
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

    c1_img, c1_txt = st.columns([1,2])
    with c1_img:
        try:
            st.image("resources/member1.png", use_container_width=True)
        except:
            st.write("👤")
    with c1_txt:
        st.write("**Ms.Napatsorn Nanum**")
        st.caption("116510905045-0")

    st.markdown("---")

    c2_img, c2_txt = st.columns([1,2])
    with c2_img:
        try:
            st.image("resources/member2.png", use_container_width=True)
        except:
            st.write("👤")
    with c2_txt:
        st.write("**Ms.Nutravee Prongsuntea**")
        st.caption("116510905046-8")

    st.markdown("---")

    c3_img, c3_txt = st.columns([1,2])
    with c3_img:
        try:
            st.image("resources/member3.png", use_container_width=True)
        except:
            st.write("👤")
    with c3_txt:
        st.write("**Ms.Supavinee Vijittamee**")
        st.caption("116510905044-3")

    st.markdown("---")

    c4_img, c4_txt = st.columns([1,2])
    with c4_img:
        try:
            st.image("resources/member4.png", use_container_width=True)
        except:
            st.write("👤")
    with c4_txt:
        st.write("**Ms.Naruemon Nedvijid**")
        st.caption("116510905050-0")