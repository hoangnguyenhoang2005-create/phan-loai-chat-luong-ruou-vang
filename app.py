import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import time
import random
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# 1. CẤU HÌNH TRANG & GIAO DIỆN KHOA HỌC DỮ LIỆU
# ==========================================
st.set_page_config(
    page_title="Hệ Thống Phân Tích Dữ Liệu & Phân Loại Chất Lượng Rượu Vang",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap');
#MainMenu, header, footer {visibility: hidden;}

@keyframes driftWine {
    0%   { transform: translate(0px, 0px) scale(1); }
    100% { transform: translate(45px, 35px) scale(1.08); }
}
@keyframes driftCyan {
    0%   { transform: translate(0px, 0px) scale(1); }
    100% { transform: translate(-45px, 30px) scale(1.08); }
}
@keyframes floatBubble {
    0%   { transform: translateY(0vh) scale(0.8); opacity: 0; }
    20%  { opacity: 0.55; }
    80%  { opacity: 0.35; }
    100% { transform: translateY(-108vh) scale(1.15); opacity: 0; }
}
@keyframes spinAura {
    0%   { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}
@keyframes pulseRing {
    0%   { box-shadow: 0 0 0 0 rgba(251, 191, 36, 0.35); }
    70%  { box-shadow: 0 0 0 14px rgba(251, 191, 36, 0); }
    100% { box-shadow: 0 0 0 0 rgba(251, 191, 36, 0); }
}
@keyframes scanSweep {
    0%   { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
@keyframes blinkDot {
    0%, 100% { opacity: 1; }
    50%      { opacity: 0.25; }
}

.stApp {
    background-color: #06080d !important;
    color: #f1f5f9;
    font-family: 'Plus Jakarta Sans', sans-serif;
}
[data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background: transparent !important;
}
.block-container {
    position: relative;
    z-index: 2;
    padding-top: 1.1rem;
    padding-bottom: 2rem;
    max-width: 1420px;
}

.ds-bg-stage {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    overflow: hidden;
    background: radial-gradient(circle at 50% 0%, #0d1220 0%, #06080d 75%);
}
.ds-bg-grid {
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(rgba(56, 189, 248, 0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(56, 189, 248, 0.04) 1px, transparent 1px);
    background-size: 46px 46px;
    mask-image: radial-gradient(ellipse at 50% 35%, rgba(0,0,0,0.95) 15%, rgba(0,0,0,0.15) 80%);
    -webkit-mask-image: radial-gradient(ellipse at 50% 35%, rgba(0,0,0,0.95) 15%, rgba(0,0,0,0.15) 80%);
}
.orb-wine {
    position: absolute;
    top: -120px; left: -80px;
    width: 540px; height: 540px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(136, 19, 55, 0.32) 0%, rgba(89, 28, 56, 0.1) 48%, transparent 72%);
    filter: blur(45px);
    animation: driftWine 18s ease-in-out infinite alternate;
}
.orb-cyan {
    position: absolute;
    top: 8%; right: -120px;
    width: 520px; height: 520px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(14, 165, 233, 0.22) 0%, rgba(30, 58, 138, 0.08) 48%, transparent 72%);
    filter: blur(50px);
    animation: driftCyan 22s ease-in-out infinite alternate;
}
.bokeh {
    position: absolute;
    bottom: -20px;
    border-radius: 50%;
    animation: floatBubble linear infinite;
}
.b1 { left: 10%; width: 5px; height: 5px; background: #fbbf24; box-shadow: 0 0 10px #fbbf24; animation-duration: 16s; }
.b2 { left: 26%; width: 4px; height: 4px; background: #38bdf8; box-shadow: 0 0 8px #38bdf8;  animation-duration: 21s; animation-delay: 3s; }
.b3 { left: 48%; width: 5px; height: 5px; background: #fbbf24; box-shadow: 0 0 10px #fbbf24; animation-duration: 18s; animation-delay: 5s; }
.b4 { left: 69%; width: 4px; height: 4px; background: #38bdf8; box-shadow: 0 0 8px #38bdf8;  animation-duration: 20s; animation-delay: 2s; }
.b5 { left: 86%; width: 5px; height: 5px; background: #f43f5e; box-shadow: 0 0 9px #f43f5e;  animation-duration: 17s; animation-delay: 4s; }

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(160deg, rgba(20, 26, 40, 0.8) 0%, rgba(13, 17, 27, 0.88) 100%) !important;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(148, 163, 184, 0.15) !important;
    border-radius: 18px !important;
    padding: 16px 20px !important;
    margin-bottom: 14px;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.05);
}

.luxury-banner {
    background: linear-gradient(125deg, rgba(26, 11, 22, 0.9) 0%, rgba(64, 17, 41, 0.82) 48%, rgba(15, 23, 42, 0.9) 100%);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(251, 191, 36, 0.35);
    border-radius: 20px;
    padding: 20px 28px;
    margin-bottom: 16px;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.52);
}
.banner-tag {
    background: rgba(56, 189, 248, 0.14);
    color: #38bdf8;
    border: 1px solid rgba(56, 189, 248, 0.35);
    padding: 3px 11px;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.8px;
    display: inline-block;
    margin-bottom: 6px;
}
.live-dot {
    display: inline-block;
    width: 8px; height: 8px;
    background: #10b981;
    border-radius: 50%;
    margin-right: 6px;
    box-shadow: 0 0 8px #10b981;
    animation: blinkDot 1.5s infinite;
}
.banner-title { font-size: 24px; font-weight: 800; color: #ffffff; margin: 0; letter-spacing: -0.4px; }
.banner-sub { font-size: 13px; color: #cbd5e1; margin: 4px 0 0 0; }

/* === THANH TABS === */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(15, 20, 32, 0.78);
    padding: 6px;
    border-radius: 14px;
    border: 1px solid rgba(148, 163, 184, 0.14);
}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {
    display: none !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    padding: 8px 18px;
    font-weight: 700;
    font-size: 13px;
    color: #94a3b8;
    border: 1px solid transparent;
    transition: all 0.2s ease;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(251, 191, 36, 0.18), rgba(56, 189, 248, 0.14)) !important;
    color: #fbbf24 !important;
    border: 1px solid rgba(251, 191, 36, 0.38) !important;
}

.stButton > button {
    border-radius: 11px !important;
    font-weight: 700 !important;
    transition: transform 0.16s ease, box-shadow 0.16s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(251, 191, 36, 0.25);
}

.pipeline-bar {
    background: linear-gradient(90deg, rgba(15, 23, 42, 0.88) 0%, rgba(36, 22, 46, 0.88) 50%, rgba(15, 23, 42, 0.88) 100%);
    background-size: 200% 100%;
    animation: scanSweep 6s linear infinite;
    border: 1px solid rgba(251, 191, 36, 0.25);
    border-radius: 14px;
    padding: 9px 16px;
    margin-bottom: 14px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11.5px;
    color: #94a3b8;
}
.pipe-step { color: #e2e8f0; font-weight: 600; }
.pipe-arrow { color: #fbbf24; margin: 0 7px; }
.pipe-metric {
    background: rgba(16, 185, 129, 0.14);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.35);
    padding: 3px 10px;
    border-radius: 8px;
    font-weight: 700;
}

.group-title {
    font-size: 12.5px;
    font-weight: 700;
    color: #fbbf24;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 8px;
}

.wine-profile-header {
    background: linear-gradient(90deg, rgba(251, 191, 36, 0.14) 0%, rgba(15, 23, 42, 0.65) 100%);
    border-left: 3px solid #fbbf24;
    padding: 10px 14px;
    border-radius: 10px;
    margin-top: 8px;
}
.wine-profile-name { font-size: 15.5px; font-weight: 800; color: #ffffff; }
.wine-profile-meta { font-size: 12px; color: #94a3b8; margin-top: 2px; }

.lab-card {
    background: rgba(15, 20, 32, 0.84);
    border: 1px solid rgba(51, 65, 85, 0.55);
    border-radius: 12px;
    padding: 10px 12px;
    margin-bottom: 9px;
    transition: transform 0.18s ease, border-color 0.18s ease;
}
.lab-card:hover {
    transform: translateY(-2px);
    border-color: rgba(56, 189, 248, 0.65);
}
.lab-top { display: flex; justify-content: space-between; align-items: center; gap: 6px; margin-bottom: 5px; }
.lab-label { font-size: 11.5px; color: #cbd5e1; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.lab-badge { font-size: 10px; font-weight: 700; padding: 2px 6px; border-radius: 5px; white-space: nowrap; flex-shrink: 0; }
.lab-value { font-family: 'JetBrains Mono', monospace; font-size: 18px; font-weight: 700; color: #f8fafc; line-height: 1.2; white-space: nowrap; }
.lab-unit { font-size: 11px; color: #fbbf24; font-weight: 600; margin-left: 4px; }
.lab-bar-bg { width: 100%; height: 4px; background: #1e2638; border-radius: 99px; margin-top: 7px; overflow: hidden; }
.lab-bar-fill { height: 100%; background: linear-gradient(90deg, #38bdf8, #fbbf24); border-radius: 99px; }
.lab-bounds { display: flex; justify-content: space-between; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 10px; color: #64748b; margin-top: 5px; gap: 4px; }
.lab-bounds span { white-space: nowrap; }
.lab-bounds b { color: #94a3b8; font-weight: 600; }

.verdict-card {
    background: radial-gradient(circle at 50% 0%, rgba(56, 20, 48, 0.88) 0%, rgba(13, 17, 28, 0.92) 78%);
    border: 1px solid rgba(251, 191, 36, 0.35);
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.48);
    margin-bottom: 14px;
}
.orb-wrapper { position: relative; width: 132px; height: 132px; margin: 10px auto; display: flex; justify-content: center; align-items: center; }
.orb-ring-spin {
    position: absolute; inset: 0; border-radius: 50%;
    background: conic-gradient(from 0deg, transparent 0%, rgba(251, 191, 36, 0.75) 35%, rgba(56, 189, 248, 0.75) 65%, transparent 100%);
    animation: spinAura 5s linear infinite;
}
.score-orb {
    position: relative; z-index: 2; width: 124px; height: 124px; border-radius: 50%;
    display: flex; flex-direction: column; justify-content: center; align-items: center;
    background: radial-gradient(circle, #141a29 0%, #0b0e17 100%);
    border: 2px solid #fbbf24;
    animation: pulseRing 2.8s infinite;
}
.big-score { font-family: 'JetBrains Mono', monospace; font-size: 46px; font-weight: 800; line-height: 1; }
.verdict-badge { display: inline-block; padding: 4px 14px; border-radius: 999px; font-size: 12px; font-weight: 700; letter-spacing: 0.6px; margin-top: 6px; }
.telemetry-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 12px; }
.tele-box { background: rgba(15, 20, 32, 0.85); border: 1px solid #242d42; border-radius: 10px; padding: 7px; }
.tele-k { font-size: 10px; color: #94a3b8; text-transform: uppercase; }
.tele-v { font-family: 'JetBrains Mono', monospace; font-size: 13.5px; font-weight: 700; color: #f8fafc; margin-top: 2px; }

.sealed-box {
    background: repeating-linear-gradient(-45deg, rgba(19, 23, 34, 0.85), rgba(19, 23, 34, 0.85) 10px, rgba(26, 32, 48, 0.85) 10px, rgba(26, 32, 48, 0.85) 20px);
    border: 1px dashed #fbbf24;
    border-radius: 14px;
    padding: 13px;
    text-align: center;
}
.revealed-box { background: rgba(18, 23, 36, 0.9); border: 1px solid #2d3852; border-radius: 14px; padding: 13px 15px; }
</style>

<div class="ds-bg-stage">
    <div class="ds-bg-grid"></div>
    <div class="orb-wine"></div>
    <div class="orb-cyan"></div>
    <div class="bokeh b1"></div>
    <div class="bokeh b2"></div>
    <div class="bokeh b3"></div>
    <div class="bokeh b4"></div>
    <div class="bokeh b5"></div>
</div>
""", unsafe_allow_html=True)

PLOTLY_CONFIG = {"displayModeBar": False}
DARK_HOVERLABEL = dict(
    namelength=0,
    bgcolor="#0f172a",
    bordercolor="#fbbf24",
    font=dict(color="#f8fafc", size=12, family="Plus Jakarta Sans")
)

FEATURE_COLS = [
    'fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar',
    'chlorides', 'free sulfur dioxide', 'total sulfur dioxide', 'density',
    'pH', 'sulphates', 'alcohol'
]

FEATURE_SPECS = {
    'alcohol':              {"label": "Nồng độ cồn",     "short": "Cồn (%)",        "unit": "% vol",  "fmt": "{:.1f}"},
    'density':              {"label": "Tỷ trọng",        "short": "Tỷ trọng",       "unit": "g/cm³",  "fmt": "{:.4f}"},
    'pH':                   {"label": "Độ pH",           "short": "Độ pH",          "unit": "pH",     "fmt": "{:.2f}"},
    'residual sugar':       {"label": "Đường dư",        "short": "Đường dư",       "unit": "g/dm³",  "fmt": "{:.1f}"},
    'fixed acidity':        {"label": "Axit cố định",    "short": "Axit cố định",   "unit": "g/dm³",  "fmt": "{:.1f}"},
    'volatile acidity':     {"label": "Axit bay hơi",    "short": "Axit bay hơi",   "unit": "g/dm³",  "fmt": "{:.2f}"},
    'citric acid':          {"label": "Axit citric",     "short": "Axit citric",    "unit": "g/dm³",  "fmt": "{:.2f}"},
    'free sulfur dioxide':  {"label": "SO₂ tự do",       "short": "SO₂ tự do",      "unit": "mg/dm³", "fmt": "{:.0f}"},
    'total sulfur dioxide': {"label": "Tổng SO₂",        "short": "Tổng SO₂",       "unit": "mg/dm³", "fmt": "{:.0f}"},
    'sulphates':            {"label": "Sunfat",          "short": "Sunfat",         "unit": "g/dm³",  "fmt": "{:.2f}"},
    'chlorides':            {"label": "Muối khoáng",     "short": "Muối khoáng",    "unit": "g/dm³",  "fmt": "{:.3f}"}
}

SCORE_CLASS_MAP = {
    0: {"score": 4, "label": "PHÂN LỚP: ĐIỂM 4 (Lớp 0)", "color": "#ef4444", "bg": "rgba(239,68,68,0.16)"},
    1: {"score": 5, "label": "PHÂN LỚP: ĐIỂM 5 (Lớp 1)", "color": "#f59e0b", "bg": "rgba(245,158,11,0.16)"},
    2: {"score": 6, "label": "PHÂN LỚP: ĐIỂM 6 (Lớp 2)", "color": "#38bdf8", "bg": "rgba(56,189,248,0.16)"},
    3: {"score": 7, "label": "PHÂN LỚP: ĐIỂM 7 (Lớp 3)", "color": "#10b981", "bg": "rgba(16,185,129,0.16)"},
    4: {"score": 8, "label": "PHÂN LỚP: ĐIỂM 8 (Lớp 4)", "color": "#fbbf24", "bg": "rgba(251,191,36,0.16)"}
}

FALLBACK_WHITE_ROWS = [
    [6.2, 0.66, 0.48, 1.2,  0.029, 29.0, 75.0,  0.9892, 3.33, 0.39, 12.8, 8],
    [6.8, 0.26, 0.42, 1.7,  0.049, 41.0, 122.0, 0.9930, 3.47, 0.48, 10.5, 8],
    [6.6, 0.16, 0.40, 1.5,  0.044, 48.0, 143.0, 0.9912, 3.54, 0.52, 12.4, 7],
    [6.6, 0.17, 0.38, 1.5,  0.032, 28.0, 112.0, 0.9914, 3.25, 0.55, 11.4, 7],
    [7.0, 0.27, 0.36, 20.7, 0.045, 45.0, 170.0, 1.0010, 3.00, 0.45, 8.8,  6],
    [6.3, 0.30, 0.34, 1.6,  0.049, 14.0, 132.0, 0.9940, 3.30, 0.49, 9.5,  6],
    [8.1, 0.28, 0.40, 6.9,  0.050, 30.0, 97.0,  0.9951, 3.26, 0.44, 10.1, 6],
    [8.1, 0.27, 0.41, 1.45, 0.033, 11.0, 63.0,  0.9908, 2.99, 0.56, 12.0, 5],
    [8.6, 0.23, 0.40, 4.2,  0.035, 17.0, 109.0, 0.9947, 3.14, 0.53, 9.7,  5],
    [6.2, 0.45, 0.26, 4.4,  0.063, 63.0, 206.0, 0.9940, 3.27, 0.52, 9.8,  4],
    [9.8, 0.36, 0.46, 10.5, 0.038, 4.0,  83.0,  0.9956, 2.89, 0.30, 10.1, 4],
]

def build_wine_profile_name(row, idx_num):
    sugar = float(row["residual sugar"])
    alc = float(row["alcohol"])
    sweetness = "Dry" if sugar <= 4.0 else ("Off-Dry" if sugar <= 12.0 else "Medium-Sweet")
    body = "Light-Bodied" if alc < 10.5 else ("Medium-Bodied" if alc <= 12.5 else "Full-Bodied")
    return f"Vinho Verde {body} {sweetness} — Lô #{idx_num:04d}"

@st.cache_resource
def load_artifacts():
    m = joblib.load("model.pkl")
    s = joblib.load("scaler.pkl")
    b = joblib.load("clip_bounds.pkl") if os.path.exists("clip_bounds.pkl") else None
    return m, s, b

model, scaler, clip_bounds = load_artifacts()
N_TREES = getattr(model, "n_estimators", 200)

def predict_batch_with_telemetry(df_features):
    t0 = time.perf_counter()
    X = df_features[FEATURE_COLS].copy()
    if clip_bounds:
        for col in FEATURE_COLS:
            if col in clip_bounds:
                X[col] = np.clip(X[col], clip_bounds[col][0], clip_bounds[col][1])
    X_scaled = scaler.transform(X)
    preds = model.predict(X_scaled)
    probs = model.predict_proba(X_scaled)
    latency_ms = (time.perf_counter() - t0) * 1000
    return preds, probs, latency_ms

@st.cache_data
def load_white_wine_dataset():
    df_white = None
    for path in [
        "winequality-white.csv",
        "data/winequality-white.csv",
        "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-white.csv"
    ]:
        try:
            temp = pd.read_csv(path, sep=";")
            if all(c in temp.columns for c in FEATURE_COLS):
                df_white = temp
                break
        except Exception:
            continue

    if df_white is None:
        df_white = pd.DataFrame(FALLBACK_WHITE_ROWS, columns=FEATURE_COLS + ["quality"])
    else:
        df_white = df_white.copy()

    df_white["Mã lô"] = [f"CVRVV-{i+1:04d}" for i in range(len(df_white))]
    df_white["Tên hồ sơ rượu"] = [
        build_wine_profile_name(row, i + 1) for i, (_, row) in enumerate(df_white.iterrows())
    ]
    df_white["Phong cách vị"] = np.where(
        df_white["residual sugar"] <= 4.0, "Dry",
        np.where(df_white["residual sugar"] <= 12.0, "Off-Dry", "Medium-Sweet")
    )
    df_white["Nguồn dữ liệu"] = "Vinho Verde DOC (Vùng Minho, Bồ Đào Nha • CVRVV Lab)"
    return df_white

white_df = load_white_wine_dataset()

STATS_REAL_MIN = white_df[FEATURE_COLS].min()
STATS_REAL_MAX = white_df[FEATURE_COLS].max()
STATS_MEAN = white_df[FEATURE_COLS].mean()
STATS_STD = white_df[FEATURE_COLS].std().replace(0, 1)
STATS_P01 = white_df[FEATURE_COLS].quantile(0.01)
STATS_P99 = white_df[FEATURE_COLS].quantile(0.99)

if "blind_row_idx" not in st.session_state:
    st.session_state.blind_row_idx = 0
if "score_revealed" not in st.session_state:
    st.session_state.score_revealed = False

def get_deviation_badge(z_score):
    if z_score >= 2.0:
        return "Cao vượt TB", "#ef4444", "rgba(239, 68, 68, 0.16)"
    elif z_score >= 0.75:
        return "Cao hơn TB", "#fbbf24", "rgba(251, 191, 36, 0.16)"
    elif z_score <= -2.0:
        return "Thấp vượt TB", "#ef4444", "rgba(239, 68, 68, 0.16)"
    elif z_score <= -0.75:
        return "Thấp hơn TB", "#38bdf8", "rgba(56, 189, 248, 0.16)"
    else:
        return "Sát mức TB", "#10b981", "rgba(16, 185, 129, 0.16)"

# ==========================================
# HERO BANNER (CHUẨN NGÀNH KHOA HỌC DỮ LIỆU)
# ==========================================
st.markdown(f"""
<div class="luxury-banner">
<div class="banner-tag"><span class="live-dot"></span>BÁO CÁO THỰC TẬP KHOA HỌC DỮ LIỆU • RANDOM FOREST ({N_TREES} TREES) • 5 PHÂN LỚP (4–8 ĐIỂM)</div>
<h1 class="banner-title">📊 Hệ Thống Phân Tích Đặc Trưng & Phân Loại Chất Lượng Rượu Vang</h1>
<p class="banner-sub">Ứng dụng thuật toán Random Forest phân tích 11 chỉ tiêu hóa lý thực nghiệm từ bộ dữ liệu Vinho Verde — Trực quan hóa thống kê đa chiều, đánh giá xác suất biểu quyết và mức độ đóng góp đặc trưng</p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs([
    "🔬 PHÂN TÍCH MẪU & DIỄN GIẢI ĐẶC TRƯNG",
    "📊 ĐỐI CHIẾU KẾT QUẢ TOÀN TẬP DỮ LIỆU (4 – 8Đ)",
    "📈 ĐÁNH GIÁ MÔ HÌNH & TRỌNG SỐ ĐẶC TRƯNG"
])

# ==========================================
# TAB 1: PHÂN TÍCH MẪU & DIỄN GIẢI ĐẶC TRƯNG
# ==========================================
with tab1:
    with st.container(border=True):
        st.markdown('<div class="group-title">🍾 1. Lựa Chọn Hồ Sơ Mẫu Thực Nghiệm (Ẩn Nhãn Thực Tế Để Kiểm Chứng)</div>', unsafe_allow_html=True)

        f_col1, f_col2 = st.columns([1.25, 1.35])
        with f_col1:
            style_filter = st.selectbox(
                "Phân loại theo đặc tính vị ngọt (đường dư):",
                [
                    "Tất cả nhóm rượu (4.898 mẫu)",
                    "Dry — Vang chát (≤ 4 g/dm³)",
                    "Off-Dry — Hơi ngọt (4–12 g/dm³)",
                    "Medium-Sweet — Ngọt vừa (> 12 g/dm³)"
                ]
            )

        mask = pd.Series(True, index=white_df.index)
        if style_filter != "Tất cả nhóm rượu (4.898 mẫu)":
            target_style = style_filter.split(" — ")[0]
            mask = mask & (white_df["Phong cách vị"] == target_style)

        filtered_indices = white_df.index[mask].tolist()
        if not filtered_indices:
            filtered_indices = white_df.index.tolist()

        if st.session_state.blind_row_idx not in filtered_indices:
            st.session_state.blind_row_idx = filtered_indices[0]
            st.session_state.score_revealed = False

        cur_pos = filtered_indices.index(st.session_state.blind_row_idx)

        with f_col2:
            st.markdown(f"<div style='font-size:13.5px; color:#cbd5e1; margin-bottom:6px;'>Chuyển nhanh trong <b>{len(filtered_indices):,}</b> mẫu ({cur_pos + 1}/{len(filtered_indices):,}):</div>", unsafe_allow_html=True)
            nav1, nav2, nav3 = st.columns(3)
            with nav1:
                if st.button("⬅️ Mẫu trước", use_container_width=True):
                    st.session_state.blind_row_idx = filtered_indices[(cur_pos - 1) % len(filtered_indices)]
                    st.session_state.score_revealed = False
                    st.rerun()
            with nav2:
                if st.button("🎲 Chọn ngẫu nhiên", use_container_width=True, type="primary"):
                    st.session_state.blind_row_idx = random.choice(filtered_indices)
                    st.session_state.score_revealed = False
                    st.rerun()
            with nav3:
                if st.button("➡️ Mẫu tiếp", use_container_width=True):
                    st.session_state.blind_row_idx = filtered_indices[(cur_pos + 1) % len(filtered_indices)]
                    st.session_state.score_revealed = False
                    st.rerun()

        chosen_idx = st.selectbox(
            f"Chọn trực tiếp hồ sơ mẫu ({len(filtered_indices):,} mẫu phù hợp — có thể gõ số lô như 4669 để tìm nhanh):",
            filtered_indices,
            index=cur_pos,
            format_func=lambda i: (
                f"{white_df.loc[i, 'Tên hồ sơ rượu']}  •  Cồn: {white_df.loc[i, 'alcohol']}%  •  Đường: {white_df.loc[i, 'residual sugar']} g/dm³"
            )
        )
        if chosen_idx != st.session_state.blind_row_idx:
            st.session_state.blind_row_idx = chosen_idx
            st.session_state.score_revealed = False
            st.rerun()

        wine_row = white_df.iloc[st.session_state.blind_row_idx]
        input_df = pd.DataFrame([[float(wine_row[c]) for c in FEATURE_COLS]], columns=FEATURE_COLS)
        preds, probs, latency_ms = predict_batch_with_telemetry(input_df)
        pred_cls = int(preds[0])
        info = SCORE_CLASS_MAP[pred_cls]
        prob_vec = probs[0]
        conf = prob_vec[pred_cls] * 100

        sorted_probs = np.sort(prob_vec)[::-1]
        vote_margin = (sorted_probs[0] - sorted_probs[1]) * 100
        shannon_entropy = -np.sum(prob_vec * np.log2(np.clip(prob_vec, 1e-9, 1.0)))
        est_votes = int(round(prob_vec[pred_cls] * N_TREES))

        st.markdown(f"""
<div class="wine-profile-header">
<div class="wine-profile-name">🍷 {wine_row['Tên hồ sơ rượu']}</div>
<div class="wine-profile-meta">
Mã lưu trữ: <b>{wine_row['Mã lô']}</b> &nbsp;•&nbsp; Đặc tính vị: <b>{wine_row['Phong cách vị']}</b> &nbsp;•&nbsp; Nguồn dữ liệu: <b>{wine_row['Nguồn dữ liệu']}</b>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown(f"""
<div class="pipeline-bar">
<div>
<span class="pipe-step">[01] Dữ liệu đầu vào (11 biến)</span>
<span class="pipe-arrow">➔</span>
<span class="pipe-step">[02] Chuẩn hóa StandardScaler</span>
<span class="pipe-arrow">➔</span>
<span class="pipe-step">[03] Random Forest ({N_TREES} cây quyết định)</span>
<span class="pipe-arrow">➔</span>
<span class="pipe-step">[04] Xác suất 5 phân lớp</span>
</div>
<div class="pipe-metric">⚡ THỜI GIAN SUY LUẬN: {latency_ms:.2f} ms | ĐỒNG THUẬN: {est_votes}/{N_TREES} CÂY</div>
</div>
""", unsafe_allow_html=True)

    col_left, col_right = st.columns([1.22, 1], gap="large")

    with col_left:
        def render_hud_metric(col_key, container):
            spec = FEATURE_SPECS[col_key]
            val = float(wine_row[col_key])
            val_str = spec["fmt"].format(val)
            min_str = spec["fmt"].format(float(STATS_REAL_MIN[col_key]))
            max_str = spec["fmt"].format(float(STATS_REAL_MAX[col_key]))
            z_score = (val - STATS_MEAN[col_key]) / STATS_STD[col_key]
            pct = float(np.clip((val - STATS_REAL_MIN[col_key]) / (STATS_REAL_MAX[col_key] - STATS_REAL_MIN[col_key] + 1e-9) * 100, 3, 100))
            badge_text, badge_color, badge_bg = get_deviation_badge(z_score)

            with container:
                st.markdown(f"""
<div class="lab-card">
<div class="lab-top">
<span class="lab-label">{spec['label']}</span>
<span class="lab-badge" style="color:{badge_color}; background:{badge_bg};">{badge_text}</span>
</div>
<div class="lab-value">{val_str}<span class="lab-unit">{spec['unit']}</span></div>
<div class="lab-bar-bg"><div class="lab-bar-fill" style="width:{pct:.0f}%;"></div></div>
<div class="lab-bounds">
<span>Thấp: <b>{min_str}</b></span>
<span>Cao: <b>{max_str}</b></span>
</div>
</div>
""", unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown('<div class="group-title">🧪 2. Chỉ Số Hóa Lý Thực Nghiệm & Ngưỡng Min – Max Toàn Tập</div>', unsafe_allow_html=True)
            r1_c1, r1_c2, r1_c3 = st.columns(3)
            render_hud_metric('alcohol', r1_c1)
            render_hud_metric('density', r1_c2)
            render_hud_metric('pH', r1_c3)

            r2_c1, r2_c2, r2_c3, r2_c4 = st.columns(4)
            render_hud_metric('residual sugar', r2_c1)
            render_hud_metric('volatile acidity', r2_c2)
            render_hud_metric('fixed acidity', r2_c3)
            render_hud_metric('citric acid', r2_c4)

            r3_c1, r3_c2, r3_c3, r3_c4 = st.columns(4)
            render_hud_metric('free sulfur dioxide', r3_c1)
            render_hud_metric('total sulfur dioxide', r3_c2)
            render_hud_metric('sulphates', r3_c3)
            render_hud_metric('chlorides', r3_c4)

        with st.container(border=True):
            st.markdown('<div class="group-title">🕸️ 3. Biểu Đồ Radar: Đối Chiếu 6 Đặc Trưng Cốt Lõi Với Trung Bình Toàn Tập</div>', unsafe_allow_html=True)
            st.caption("Vòng lục giác đo vị trí mẫu trên thang Min–Max (0% → 100%). Số in đậm là giá trị thực của mẫu, trong ngoặc là trung bình của 4.898 mẫu.")

            radar_cols = ['alcohol', 'volatile acidity', 'residual sugar', 'sulphates', 'pH', 'density']
            sample_pcts = [
                float(np.clip((float(wine_row[c]) - STATS_P01[c]) / (STATS_P99[c] - STATS_P01[c] + 1e-9) * 100, 5, 100))
                for c in radar_cols
            ]
            mean_pcts = [
                float(np.clip((STATS_MEAN[c] - STATS_P01[c]) / (STATS_P99[c] - STATS_P01[c] + 1e-9) * 100, 5, 100))
                for c in radar_cols
            ]
            radar_labels = [
                f"{FEATURE_SPECS[c]['short']}<br><b>{FEATURE_SPECS[c]['fmt'].format(float(wine_row[c]))}</b> <span style='color:#94a3b8;font-size:10.5px'>(TB: {FEATURE_SPECS[c]['fmt'].format(float(STATS_MEAN[c]))})</span>"
                for c in radar_cols
            ]
            sample_real_txt = [f"{FEATURE_SPECS[c]['fmt'].format(float(wine_row[c]))} {FEATURE_SPECS[c]['unit']}" for c in radar_cols]
            mean_real_txt = [f"{FEATURE_SPECS[c]['fmt'].format(float(STATS_MEAN[c]))} {FEATURE_SPECS[c]['unit']}" for c in radar_cols]

            fig_radar = go.Figure()
            fig_radar.add_trace(go.Scatterpolar(
                r=mean_pcts + [mean_pcts[0]],
                theta=radar_labels + [radar_labels[0]],
                customdata=mean_real_txt + [mean_real_txt[0]],
                fill='toself',
                name='Trung bình toàn tập',
                line=dict(color='#38bdf8', width=2, dash='dash'),
                marker=dict(size=6, color='#38bdf8'),
                fillcolor='rgba(56, 189, 248, 0.14)',
                hovertemplate="Trung bình: <b>%{customdata}</b><extra></extra>"
            ))
            fig_radar.add_trace(go.Scatterpolar(
                r=sample_pcts + [sample_pcts[0]],
                theta=radar_labels + [radar_labels[0]],
                customdata=sample_real_txt + [sample_real_txt[0]],
                fill='toself',
                name=f"Mẫu {wine_row['Mã lô']}",
                line=dict(color='#fbbf24', width=3),
                marker=dict(size=7, color='#fbbf24'),
                fillcolor='rgba(251, 191, 36, 0.28)',
                hovertemplate="Mẫu đang xét: <b>%{customdata}</b><extra></extra>"
            ))
            fig_radar.update_layout(
                template="plotly_dark",
                polar=dict(
                    bgcolor='rgba(15, 21, 35, 0.72)',
                    radialaxis=dict(
                        visible=True, range=[0, 105],
                        tickvals=[25, 50, 75, 100],
                        ticktext=["25%", "50%", "75%", "Max"],
                        tickfont=dict(size=9.5, color="#64748b"),
                        gridcolor='#2a364f', linecolor='#2a364f'
                    ),
                    angularaxis=dict(gridcolor='#2a364f', linecolor='#334155', tickfont=dict(size=11.5, color='#f8fafc'))
                ),
                hoverlabel=DARK_HOVERLABEL,
                showlegend=True,
                legend=dict(
                    orientation="h", yanchor="bottom", y=-0.22, xanchor="center", x=0.5,
                    font=dict(size=12, color="#f1f5f9"), bgcolor="rgba(0,0,0,0)"
                ),
                height=360,
                margin=dict(l=95, r=95, t=30, b=50),
                paper_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_radar, use_container_width=True, theme=None, config=PLOTLY_CONFIG)

            z_map = {c: (float(wine_row[c]) - STATS_MEAN[c]) / STATS_STD[c] for c in radar_cols}
            high_traits = [
                f"<b>{FEATURE_SPECS[c]['label']}</b> ({FEATURE_SPECS[c]['fmt'].format(float(wine_row[c]))} {FEATURE_SPECS[c]['unit']})"
                for c in sorted(radar_cols, key=lambda x: z_map[x], reverse=True) if z_map[c] > 0.65
            ][:2]
            low_traits = [
                f"<b>{FEATURE_SPECS[c]['label']}</b> ({FEATURE_SPECS[c]['fmt'].format(float(wine_row[c]))} {FEATURE_SPECS[c]['unit']})"
                for c in sorted(radar_cols, key=lambda x: z_map[x]) if z_map[c] < -0.65
            ][:2]

            notes = []
            if high_traits:
                notes.append(f"cao vượt trội ở {', '.join(high_traits)}")
            if low_traits:
                notes.append(f"thấp hơn rõ rệt ở {', '.join(low_traits)}")
            summary_txt = f"So với mặt bằng chung, mẫu <b>{wine_row['Mã lô']}</b> " + (" và ".join(notes) if notes else "có 6 chỉ số cốt lõi khá cân bằng, bám sát mức trung bình toàn tập") + "."

            st.markdown(f"""
<div style="background:rgba(56,189,248,0.08); border-left:3px solid #38bdf8; padding:9px 12px; border-radius:8px; font-size:12.5px; color:#e2e8f0; margin-top:4px;">
💡 <b>Đọc nhanh biểu đồ:</b> {summary_txt}
</div>
""", unsafe_allow_html=True)

    with col_right:
        st.markdown(f"""
<div class="verdict-card">
<div style="font-family:'JetBrains Mono', monospace; font-size:11.5px; color:#38bdf8; letter-spacing:1.2px;">
● KẾT QUẢ PHÂN LOẠI CHẤT LƯỢNG (RANDOM FOREST)
</div>
<div class="orb-wrapper">
<div class="orb-ring-spin"></div>
<div class="score-orb" style="border-color:{info['color']};">
<div class="big-score" style="color:{info['color']};">{info['score']}</div>
<div style="font-size:11px; color:#94a3b8; font-family:'JetBrains Mono', monospace;">THANG 4–8Đ</div>
</div>
</div>
<div class="verdict-badge" style="background:{info['bg']}; color:{info['color']}; border: 1px solid {info['color']}55;">
{info['label']}
</div>
<div class="telemetry-grid">
<div class="tele-box">
<div class="tele-k">Xác suất lớp</div>
<div class="tele-v" style="color:{info['color']};">{conf:.1f}%</div>
</div>
<div class="tele-box">
<div class="tele-k">Biên độ thắng</div>
<div class="tele-v">+{vote_margin:.1f}%</div>
</div>
<div class="tele-box">
<div class="tele-k">Entropy thông tin</div>
<div class="tele-v">{shannon_entropy:.2f} bit</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown('<div class="group-title">🔐 Đối Chiếu Nhãn Thực Tế Từ Chuyên Gia</div>', unsafe_allow_html=True)
            if "quality" in wine_row:
                if not st.session_state.score_revealed:
                    st.markdown("""
<div class="sealed-box">
<div style="font-size:13.5px; font-weight:700; color:#fbbf24; margin-bottom:3px;">
🔒 NHÃN CHẤT LƯỢNG THỰC TẾ ĐANG ĐƯỢC ẨN
</div>
<div style="font-size:12px; color:#94a3b8;">
Mở nhãn thực tế để đối chiếu kết quả dự đoán của Random Forest với đánh giá từ chuyên gia.
</div>
</div>
""", unsafe_allow_html=True)
                    st.write("")
                    if st.button("👁️ Hiển Thị Nhãn Thực Tế Để Đối Chiếu", use_container_width=True):
                        st.session_state.score_revealed = True
                        st.rerun()
                else:
                    raw_real = int(wine_row["quality"])
                    binned_real = int(np.clip(raw_real, 4, 8))
                    diff = info["score"] - binned_real

                    if diff == 0:
                        verdict_line = '<span style="color:#10b981; font-size:13.5px; font-weight:800;">🎯 TRÙNG KHỚP CHÍNH XÁC 100% VỚI NHÃN THỰC TẾ!</span>'
                    elif abs(diff) == 1:
                        verdict_line = f'<span style="color:#38bdf8; font-size:13.5px; font-weight:800;">✨ SÁT NÚT (Chênh lệch {diff:+d} điểm — Trong biên độ ±1đ)</span>'
                    else:
                        verdict_line = f'<span style="color:#f59e0b; font-size:13.5px; font-weight:800;">⚠️ LỆCH {diff:+d} MỨC ĐIỂM SO VỚI NHÃN THỰC TẾ</span>'

                    st.markdown(f"""
<div class="revealed-box">
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
<span style="color:#94a3b8; font-size:12.5px;">Điểm chuyên gia đánh giá:</span>
<span style="font-family:'JetBrains Mono', monospace; color:#ffffff; font-size:21px; font-weight:800;">{raw_real}/10 <span style="font-size:12px; color:#94a3b8;">(Lớp {binned_real}đ)</span></span>
</div>
<div style="padding-top:8px; border-top:1px solid #262d3d;">
{verdict_line}
</div>
</div>
""", unsafe_allow_html=True)
                    st.write("")
                    if st.button("➡️ Chuyển Sang Mẫu Tiếp Theo", use_container_width=True):
                        st.session_state.blind_row_idx = filtered_indices[(cur_pos + 1) % len(filtered_indices)]
                        st.session_state.score_revealed = False
                        st.rerun()

        with st.container(border=True):
            st.markdown('<div class="group-title">📊 Phân Phối Xác Suất Hậu Nghiệm Trên 5 Phân Lớp (predict_proba)</div>', unsafe_allow_html=True)
            prob_df = pd.DataFrame({
                "Mức điểm": [f"Điểm {SCORE_CLASS_MAP[i]['score']}" for i in range(5)],
                "Xác suất (%)": np.round(prob_vec * 100, 1)
            })
            fig_prob = px.bar(
                prob_df, x="Mức điểm", y="Xác suất (%)",
                text=prob_df["Xác suất (%)"].apply(lambda x: f"{x:.1f}%"),
                color="Xác suất (%)",
                color_continuous_scale=["#1e293b", "#be123c", "#fbbf24"]
            )
            fig_prob.update_layout(
                template="plotly_dark",
                hoverlabel=DARK_HOVERLABEL,
                height=210, margin=dict(l=10, r=10, t=14, b=10),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                coloraxis_showscale=False,
                xaxis=dict(title="", tickfont=dict(color="#f1f5f9", size=12)),
                yaxis=dict(title="", range=[0, 115], showgrid=True, gridcolor="#232d42", tickfont=dict(color="#94a3b8"))
            )
            fig_prob.update_traces(
                textposition="outside",
                cliponaxis=False,
                textfont=dict(color="#f8fafc", size=11.5),
                hovertemplate="<b>%{x}</b>: %{y:.1f}% cây biểu quyết<extra></extra>"
            )
            st.plotly_chart(fig_prob, use_container_width=True, theme=None, config=PLOTLY_CONFIG)

        with st.container(border=True):
            st.markdown('<div class="group-title">📈 6 Đặc Trưng Tác Động Mạnh Nhất Đến Mẫu Đang Xét</div>', unsafe_allow_html=True)
            z_vals = np.array([(float(wine_row[c]) - STATS_MEAN[c]) / STATS_STD[c] for c in FEATURE_COLS])
            weighted_signal = z_vals * model.feature_importances_ * 100
            real_val_texts = [
                f"{FEATURE_SPECS[c]['fmt'].format(float(wine_row[c]))} {FEATURE_SPECS[c]['unit']}"
                for c in FEATURE_COLS
            ]
            attr_df = pd.DataFrame({
                "Chỉ số": [FEATURE_SPECS[c]["short"] for c in FEATURE_COLS],
                "Mức tác động": np.round(weighted_signal, 2),
                "Abs": np.abs(weighted_signal),
                "Giá trị thực": real_val_texts
            }).sort_values("Abs", ascending=True).tail(6)

            max_bound = max(28.0, float(attr_df["Abs"].max()) * 1.45)
            colors_attr = ["#fbbf24" if v >= 0 else "#38bdf8" for v in attr_df["Mức tác động"]]
            fig_attr = go.Figure(go.Bar(
                x=attr_df["Mức tác động"],
                y=attr_df["Chỉ số"],
                customdata=attr_df["Giá trị thực"],
                orientation='h',
                marker_color=colors_attr,
                text=attr_df["Mức tác động"].apply(lambda v: f"{v:+.2f}"),
                textposition="outside",
                cliponaxis=False,
                textfont=dict(color="#f8fafc", size=11),
                hovertemplate="<b>%{y}</b> (Đo thực tế: %{customdata})<br>Chỉ số tác động: <b>%{x:+.2f}</b><extra></extra>"
            ))
            fig_attr.update_layout(
                template="plotly_dark",
                hoverlabel=DARK_HOVERLABEL,
                height=225, margin=dict(l=12, r=20, t=10, b=12),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                xaxis=dict(
                    title="Chỉ số tác động (Z-score × Trọng số đặc trưng)",
                    range=[-max_bound, max_bound],
                    zeroline=True, zerolinecolor="#475569", gridcolor="#232d42",
                    tickfont=dict(color="#94a3b8"), title_font=dict(size=10.5, color="#94a3b8")
                ),
                yaxis=dict(title="", tickfont=dict(color="#f1f5f9", size=11.5))
            )
            st.plotly_chart(fig_attr, use_container_width=True, theme=None, config=PLOTLY_CONFIG)

# ==========================================
# TAB 2: ĐỐI CHIẾU KẾT QUẢ TOÀN TẬP DỮ LIỆU (4 – 8Đ)
# ==========================================
with tab2:
    eval_df = white_df.copy()
    preds_all, probs_all, batch_ms = predict_batch_with_telemetry(eval_df)
    eval_df["Điểm mô hình dự đoán"] = [SCORE_CLASS_MAP[int(p)]["score"] for p in preds_all]
    eval_df["Xác suất (%)"] = np.round(probs_all.max(axis=1) * 100, 1)

    has_ground_truth = "quality" in eval_df.columns
    if has_ground_truth:
        eval_df["Điểm gốc (0-10)"] = eval_df["quality"].astype(int)
        eval_df["Điểm thật (Lớp 4-8)"] = np.clip(eval_df["Điểm gốc (0-10)"], 4, 8)
        exact_acc = (eval_df["Điểm mô hình dự đoán"] == eval_df["Điểm thật (Lớp 4-8)"]).mean() * 100
        within_one_acc = (np.abs(eval_df["Điểm mô hình dự đoán"] - eval_df["Điểm thật (Lớp 4-8)"]) <= 1).mean() * 100

    with st.container(border=True):
        st.markdown('<div class="group-title">📌 Tổng Hợp Kết Quả Đối Chiếu Trên Toàn Bộ Tập Dữ Liệu (winequality-white.csv)</div>', unsafe_allow_html=True)
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Tổng số mẫu thực nghiệm", f"{len(eval_df):,} mẫu", f"Suy luận trong {batch_ms:.1f} ms")
        if has_ground_truth:
            k2.metric("Khớp chính xác 5 lớp", f"{exact_acc:.1f}%", "Trùng đúng mức điểm")
            k3.metric("Chính xác trong biên độ ±1đ", f"{within_one_acc:.1f}%", "Sai số tối đa 1 mức")
            k4.metric("Điểm TB Dự đoán / Thực tế", f"{eval_df['Điểm mô hình dự đoán'].mean():.2f} / {eval_df['Điểm thật (Lớp 4-8)'].mean():.2f}")
        else:
            k2.metric("Điểm dự đoán trung bình", f"{eval_df['Điểm mô hình dự đoán'].mean():.2f} / 10")
            k3.metric("Mức điểm phổ biến nhất", f"{eval_df['Điểm mô hình dự đoán'].mode()[0]} điểm")
            k4.metric("Xác suất trung bình", f"{eval_df['Xác suất (%)'].mean():.1f}%")

    with st.container(border=True):
        dist_df = pd.DataFrame({
            "Mức điểm": [f"Điểm {s}" for s in range(4, 9)],
            "Random Forest dự đoán": [(eval_df["Điểm mô hình dự đoán"] == s).sum() for s in range(4, 9)]
        })
        fig_dist = go.Figure()
        max_y_dist = int(dist_df["Random Forest dự đoán"].max())
        if has_ground_truth:
            dist_df["Điểm thật (Lớp 4-8)"] = [(eval_df["Điểm thật (Lớp 4-8)"] == s).sum() for s in range(4, 9)]
            max_y_dist = max(max_y_dist, int(dist_df["Điểm thật (Lớp 4-8)"].max()))
            fig_dist.add_trace(go.Bar(
                name="Nhãn thực tế (Lớp 4-8)",
                x=dist_df["Mức điểm"],
                y=dist_df["Điểm thật (Lớp 4-8)"],
                marker_color="#38bdf8",
                text=dist_df["Điểm thật (Lớp 4-8)"],
                textposition="outside",
                cliponaxis=False,
                textfont=dict(color="#f8fafc"),
                hovertemplate="<b>%{x}</b> (Thực tế): %{y:,} mẫu<extra></extra>"
            ))
        fig_dist.add_trace(go.Bar(
            name="Random Forest dự đoán",
            x=dist_df["Mức điểm"],
            y=dist_df["Random Forest dự đoán"],
            marker_color="#fbbf24",
            text=dist_df["Random Forest dự đoán"],
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#f8fafc"),
            hovertemplate="<b>%{x}</b> (Dự đoán): %{y:,} mẫu<extra></extra>"
        ))
        fig_dist.update_layout(
            template="plotly_dark",
            hoverlabel=DARK_HOVERLABEL,
            barmode="group",
            title=dict(text="So sánh phân bố số lượng mẫu giữa nhãn thực tế và mô hình Random Forest (4 → 8 điểm)", font=dict(color="#f8fafc", size=15)),
            height=340, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, font=dict(color="#f1f5f9")),
            xaxis=dict(tickfont=dict(color="#f1f5f9")),
            yaxis=dict(range=[0, max(10, int(max_y_dist * 1.18))], gridcolor="#232d42", tickfont=dict(color="#94a3b8"))
        )
        st.plotly_chart(fig_dist, use_container_width=True, theme=None, config=PLOTLY_CONFIG)

    with st.container(border=True):
        st.markdown('<div class="group-title">📋 Bảng Tra Cứu Chi Tiết Kết Quả Phân Loại</div>', unsafe_allow_html=True)
        tbl_filter = st.selectbox(
            "Lọc danh sách mẫu theo mức điểm mô hình dự đoán:",
            ["Tất cả 5 mức điểm", "Điểm 8", "Điểm 7", "Điểm 6", "Điểm 5", "Điểm 4"]
        )
        view_df = eval_df.copy()
        if tbl_filter != "Tất cả 5 mức điểm":
            target_s = int(tbl_filter.split()[1])
            view_df = view_df[view_df["Điểm mô hình dự đoán"] == target_s]

        show_cols = (
            ["Tên hồ sơ rượu", "Điểm thật (Lớp 4-8)", "Điểm mô hình dự đoán", "Xác suất (%)", "alcohol", "volatile acidity", "density", "residual sugar", "pH"]
            if has_ground_truth else
            ["Tên hồ sơ rượu", "Điểm mô hình dự đoán", "Xác suất (%)", "alcohol", "volatile acidity", "density", "residual sugar", "pH"]
        )
        st.dataframe(view_df[show_cols].head(200), hide_index=True, use_container_width=True, height=340)

# ==========================================
# TAB 3: ĐÁNH GIÁ MÔ HÌNH & TRỌNG SỐ ĐẶC TRƯNG
# ==========================================
with tab3:
    with st.container(border=True):
        st.markdown('<div class="group-title">📈 Thông Số Huấn Luyện & Đánh Giá Trên Tập Kiểm Thử (Test Set)</div>', unsafe_allow_html=True)
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Thuật toán chính", "Random Forest", f"{N_TREES} Decision Trees")
        m2.metric("Độ chính xác tập Test", "62.0%", "Phân loại 5 lớp (4–8đ)")
        m3.metric("Chỉ số ROC-AUC", "0.81 – 0.91", "One-vs-Rest đa lớp")
        m4.metric("Cân bằng dữ liệu", "SMOTE", "1,758 mẫu / mỗi phân lớp")

    c_l, c_r = st.columns(2, gap="large")
    with c_l:
        with st.container(border=True):
            df_m = pd.DataFrame({
                "Thuật toán": ["Random Forest", "XGBoost", "KNN", "Decision Tree", "SVM"],
                "Độ chính xác (%)": [62.0, 61.0, 57.0, 53.0, 49.0]
            })
            fig1 = px.bar(
                df_m, x="Thuật toán", y="Độ chính xác (%)", text="Độ chính xác (%)",
                color="Độ chính xác (%)", color_continuous_scale=["#3a1226", "#be123c", "#fbbf24"]
            )
            fig1.update_layout(
                template="plotly_dark",
                hoverlabel=DARK_HOVERLABEL,
                title=dict(text="Đối sánh độ chính xác 5 thuật toán trên tập Test", font=dict(color="#f8fafc", size=15)),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False,
                xaxis=dict(title="", tickfont=dict(color="#f1f5f9")),
                yaxis=dict(range=[0, 72], gridcolor="#232d42", tickfont=dict(color="#94a3b8"))
            )
            fig1.update_traces(
                textposition="outside",
                cliponaxis=False,
                textfont=dict(color="#f8fafc"),
                hovertemplate="<b>%{x}</b>: %{y:.1f}%<extra></extra>"
            )
            st.plotly_chart(fig1, use_container_width=True, theme=None, config=PLOTLY_CONFIG)

    with c_r:
        with st.container(border=True):
            df_imp = pd.DataFrame({
                "Chỉ tiêu": [FEATURE_SPECS[c]["label"] for c in FEATURE_COLS],
                "Trọng số (%)": np.round(model.feature_importances_ * 100, 1)
            }).sort_values("Trọng số (%)")
            max_imp = float(df_imp["Trọng số (%)"].max())
            fig2 = px.bar(
                df_imp, x="Trọng số (%)", y="Chỉ tiêu", orientation="h", text="Trọng số (%)",
                color="Trọng số (%)", color_continuous_scale=["#3a1226", "#be123c", "#fbbf24"]
            )
            fig2.update_layout(
                template="plotly_dark",
                hoverlabel=DARK_HOVERLABEL,
                title=dict(text="Mức độ quan trọng toàn cục của 11 đặc trưng (Feature Importance)", font=dict(color="#f8fafc", size=15)),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", coloraxis_showscale=False,
                xaxis=dict(range=[0, max_imp * 1.2], gridcolor="#232d42", tickfont=dict(color="#94a3b8")),
                yaxis=dict(title="", tickfont=dict(color="#f1f5f9"))
            )
            fig2.update_traces(
                textposition="outside",
                cliponaxis=False,
                textfont=dict(color="#f8fafc"),
                hovertemplate="<b>%{y}</b>: %{x:.1f}% trọng số<extra></extra>"
            )
            st.plotly_chart(fig2, use_container_width=True, theme=None, config=PLOTLY_CONFIG)

    if "quality" in white_df.columns:
        with st.container(border=True):
            st.markdown('<div class="group-title">🎯 Ma Trận Nhầm Lẫn Trên Toàn Tập Dữ Liệu Gốc (4,898 Mẫu)</div>', unsafe_allow_html=True)
            st.caption("Trực quan hóa khả năng phân tách đúng 5 mức điểm trên đường chéo chính và kiểm chứng sai số tập trung ở biên độ ±1 điểm.")
            ai_base_scores = [SCORE_CLASS_MAP[int(p)]["score"] for p in preds_all]
            real_base_scores = np.clip(white_df["quality"].astype(int), 4, 8)
            score_labels = [4, 5, 6, 7, 8]
            cm = pd.crosstab(
                real_base_scores,
                pd.Series(ai_base_scores, name="Dự đoán"),
                rownames=["Điểm thật"],
                colnames=["Dự đoán"]
            ).reindex(index=score_labels, columns=score_labels, fill_value=0)

            fig_cm = px.imshow(
                cm.values,
                x=[f"Dự đoán: {s}đ" for s in score_labels],
                y=[f"Thật: {s}đ" for s in score_labels],
                text_auto=True,
                color_continuous_scale=["#131826", "#701a3c", "#fbbf24"]
            )
            fig_cm.update_traces(
                hovertemplate="Thực tế: <b>%{y}</b><br>Mô hình dự đoán: <b>%{x}</b><br>Số lượng: <b>%{z:,} mẫu</b><extra></extra>"
            )
            fig_cm.update_layout(
                template="plotly_dark",
                hoverlabel=DARK_HOVERLABEL,
                height=380, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                coloraxis_showscale=False,
                xaxis=dict(tickfont=dict(color="#f1f5f9")),
                yaxis=dict(tickfont=dict(color="#f1f5f9"))
            )
            st.plotly_chart(fig_cm, use_container_width=True, theme=None, config=PLOTLY_CONFIG)