import streamlit as st
import requests
from datetime import datetime, timedelta
import pytz

# 1. 페이지 설정
st.set_page_config(page_title="👑✨ ULTRA LUXURY ROYAL QUEEN WEATHER ✨👑", page_icon="👑", layout="centered")

# 2. 귀여움 제로, 세상에서 가장 화려한 하이퍼 럭셔리 퀸 CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Noto+Sans+KR:wght@700;900&display=swap');

    /* 전체 배경: 다크 로열 핑크 & 메탈릭 오로라 폭포 */
    .stApp {
        background: linear-gradient(135deg, #2b0018 0%, #4a0026 25%, #880e4f 50%, #ad1457 75%, #ff1493 100%);
        background-size: 400% 400%;
        animation: ultraGradient 6s ease infinite;
        font-family: 'Noto Sans KR', sans-serif;
        overflow-x: hidden;
    }

    @keyframes ultraGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* 다이아몬드 레이저 반짝이 오버레이 */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background-image: 
            radial-gradient(#ffffff 2px, transparent 2px),
            radial-gradient(#ff007f 1.5px, transparent 1.5px),
            radial-gradient(#ffd700 2.5px, transparent 2.5px);
        background-size: 50px 50px, 30px 30px, 90px 90px;
        background-position: 0 0, 10px 15px, 30px 45px;
        animation: laserTwinkle 1.2s infinite alternate;
        pointer-events: none;
        z-index: 0;
        opacity: 0.9;
    }

    @keyframes laserTwinkle {
        0% { opacity: 0.4; transform: scale(1); filter: brightness(1); }
        100% { opacity: 1; transform: scale(1.03); filter: brightness(1.5); }
    }

    /* 폭포처럼 쏟아지는 대형 보석/다이아몬드 파티클 */
    .raining-gems {
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        pointer-events: none;
        z-index: 1;
        overflow: hidden;
    }
    .gem-item {
        position: absolute;
        font-size: 2.5rem;
        animation: fallDown 5s linear infinite;
        opacity: 0.9;
        filter: drop-shadow(0 0 12px #ff007f) drop-shadow(0 0 20px #ffd700);
    }
    @keyframes fallDown {
        0% { transform: translateY(-10vh) rotate(0deg) scale(0.9); opacity: 0; }
        15% { opacity: 1; }
        85% { opacity: 1; }
        100% { transform: translateY(105vh) rotate(720deg) scale(1.4); opacity: 0; }
    }

    /* 최상단 헤더 박스: 메탈릭 골드 & 네온 핫핑크 프레임 */
    .queen-header-box {
        background: linear-gradient(135deg, rgba(20, 0, 10, 0.9), rgba(60, 0, 30, 0.9));
        border: 4px solid #ffd700;
        border-radius: 30px;
        padding: 25px 15px;
        text-align: center;
        box-shadow: 0 0 40px #ff007f, inset 0 0 25px #ffd700;
        margin-bottom: 25px;
        position: relative;
        z-index: 2;
    }
    .queen-title {
        font-family: 'Cinzel', serif;
        font-size: 2.8rem;
        font-weight: 900;
        background: linear-gradient(90deg, #ffd700, #ff007f, #ffffff, #ffd700);
        background-size: 300% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: goldShine 2.5s linear infinite;
        filter: drop-shadow(0 0 10px rgba(255, 215, 0, 0.8));
        margin: 0;
        letter-spacing: 2px;
    }
    @keyframes goldShine {
        to { background-position: 300% center; }
    }
    .queen-subtitle {
        color: #ff80bf;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 10px;
        text-shadow: 0 0 8px #ff007f;
        letter-spacing: 1px;
    }

    /* 구 선택 셀렉트박스 럭셔리 스타일 */
    div[data-baseweb="select"] > div {
        background: linear-gradient(135deg, #3a0020, #1a0010) !important;
        border: 3px solid #ffd700 !important;
        border-radius: 20px !important;
        box-shadow: 0 0 25px #ff007f !important;
        color: #ffd700 !important;
        font-weight: 900 !important;
        font-size: 1.1rem !important;
    }

    /* 오늘 날씨 메인 하이퍼 럭셔리 카드 */
    .queen-main-card {
        background: linear-gradient(145deg, rgba(40, 0, 20, 0.95), rgba(80, 0, 40, 0.92));
        border: 5px solid #ffd700;
        border-radius: 40px;
        padding: 40px 20px;
        text-align: center;
        box-shadow: 
            0 0 50px #ff007f,
            0 0 100px rgba(255, 215, 0, 0.5),
            inset 0 0 35px #ff007f;
        margin-top: 15px;
        margin-bottom: 35px;
        position: relative;
        z-index: 2;
        animation: queenPulse 2s infinite alternate;
    }
    @keyframes queenPulse {
        0% { box-shadow: 0 0 30px #ff007f, 0 0 60px rgba(255,215,0,0.4), inset 0 0 20px #ff007f; }
        100% { box-shadow: 0 0 60px #ff007f, 0 0 120px rgba(255,215,0,0.8), inset 0 0 45px #ffd700; }
    }
    .queen-badge {
        background: linear-gradient(90deg, #ff007f, #ffd700, #ff007f);
        background-size: 200% auto;
        animation: goldShine 3s linear infinite;
        color: #2b0018;
        padding: 8px 28px;
        border-radius: 35px;
        font-size: 1.25rem;
        font-weight: 900;
        display: inline-block;
        box-shadow: 0 0 20px #ffd700;
        border: 2px solid #ffffff;
        margin-bottom: 15px;
    }
    .queen-temp {
        font-size: 5rem;
        font-weight: 900;
        color: #ffffff;
        text-shadow: 0 0 20px #ff007f, 0 0 40px #ff007f, 3px 3px 0px #ffd700;
        margin: 5px 0;
    }
    .queen-sky {
        font-size: 1.8rem;
        font-weight: 900;
        color: #ffd700;
        background: rgba(0, 0, 0, 0.6);
        border-radius: 20px;
        padding: 8px 22px;
        display: inline-block;
        margin-bottom: 15px;
        border: 2px solid #ff007f;
        box-shadow: 0 0 15px #ff007f;
    }
    .queen-pop {
        font-size: 1.4rem;
        font-weight: 900;
        color: #2b0018;
        background: linear-gradient(45deg, #ffd700, #ff80bf);
        display: inline-block;
        padding: 10px 28px;
        border-radius: 30px;
        box-shadow: 0 0 25px #ffd700;
        border: 2px solid #ffffff;
        margin-bottom: 18px;
    }
    .queen-sub {
        font-size: 1.05rem;
        font-weight: 900;
        color: #ffffff;
        background: rgba(20, 0, 10, 0.8);
        padding: 8px 20px;
        border-radius: 20px;
        display: inline-block;
        border: 2px solid #ff007f;
        box-shadow: 0 0 10px #ff007f;
    }

    /* 시간대별(아침/정오/저녁) 하이퍼 카드 */
    .slot-queen-card {
        background: linear-gradient(180deg, rgba(50, 0, 25, 0.95), rgba(20, 0, 10, 0.95));
        border: 3px solid #ffd700;
        border-radius: 30px;
        padding: 22px 10px;
        text-align: center;
        box-shadow: 0 0 25px #ff007f, inset 0 0 15px rgba(255, 215, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        position: relative;
        z-index: 2;
        margin-bottom: 12px;
    }
    .slot-queen-card:hover {
        transform: translateY(-10px) scale(1.05);
        box-shadow: 0 0 40px #ffd700, 0 0 70px #ff007f;
        border-color: #ffffff;
    }
    .slot-title {
        font-size: 1.15rem;
        font-weight: 900;
        color: #2b0018;
        background: linear-gradient(90deg, #ffd700, #ff80bf);
        border-radius: 18px;
        padding: 6px 12px;
        margin-bottom: 12px;
        box-shadow: 0 0 12px #ffd700;
    }
    .slot-temp {
        font-size: 2.5rem;
        font-weight: 900;
        color: #ffffff;
        text-shadow: 0 0 15px #ff007f;
        margin: 5px 0;
    }
    .slot-main {
        font-size: 1.1rem;
        font-weight: 900;
        color: #ffd700;
        margin-bottom: 10px;
        line-height: 1.4;
    }
    .slot-sub {
        font-size: 0.85rem;
        font-weight: 700;
        color: #ff80bf;
        background: rgba(0, 0, 0, 0.5);
        border-radius: 12px;
        padding: 6px;
        border: 1px solid #ff007f;
    }

    /* 탭(Tab) 럭셔리 골드/핑크 버튼화 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 15px;
        justify-content: center;
        position: relative;
        z-index: 2;
    }
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(180deg, #3a0020, #1a0010);
        border: 2px solid #ffd700;
        border-radius: 20px;
        color: #ff80bf;
        font-size: 1.15rem;
        font-weight: 900;
        padding: 12px 25px;
        box-shadow: 0 0 15px #ff007f;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #ffd700, #ff007f, #ffd700) !important;
        background-size: 200% auto !important;
        animation: goldShine 2s linear infinite !important;
        color: #2b0018 !important;
        border: 3px solid #ffffff !important;
        box-shadow: 0 0 35px #ffd700 !important;
        transform: scale(1.08);
    }
    </style>

    <!-- 화면 전체를 폭포처럼 낙하하는 다이아몬드 & 보석 파티클 -->
    <div class="raining-gems">
        <div class="gem-item" style="left: 4%; animation-delay: 0s;">💎</div>
        <div class="gem-item" style="left: 14%; animation-delay: 1.8s;">👑</div>
        <div class="gem-item" style="left: 26%; animation-delay: 3.5s;">✨</div>
        <div class="gem-item" style="left: 38%; animation-delay: 0.8s;">🔥</div>
        <div class="gem-item" style="left: 52%; animation-delay: 2.5s;">💫</div>
        <div class="gem-item" style="left: 65%; animation-delay: 4.2s;">💎</div>
        <div class="gem-item" style="left: 78%; animation-delay: 1.2s;">👑</div>
        <div class="gem-item" style="left: 90%; animation-delay: 3.0s;">✨</div>
    </div>
""", unsafe_allow_html=True)

# 3. 서울시 25개 자치구 기상청 격자 좌표 (nx, ny)
SEOUL_DISTRICTS = {
    "강남구": (61, 126), "강동구": (62, 126), "강북구": (61, 128), "강서구": (58, 126),
    "관악구": (59, 125), "광진구": (62, 126), "구로구": (58, 125), "금천구": (59, 124),
    "노원구": (61, 129), "도봉구": (61, 129), "동대문구": (61, 127), "동작구": (59, 125),
    "마포구": (59, 127), "서대문구": (59, 127), "서초구": (61, 125), "성동구": (61, 127),
    "성북구": (61, 127), "송파구": (62, 126), "양천구": (58, 126), "영등포구": (58, 126),
    "용산구": (60, 126), "은평구": (59, 127), "종로구": (60, 127), "중구": (60, 127),
    "중랑구": (62, 128)
}

# 4. 기상청 발표 시각 계산 함수
def get_base_datetime():
    kst = pytz.timezone('Asia/Seoul')
    now = datetime.now(kst)
    base_times = [2, 5, 8, 11, 14, 17, 20, 23]
    target_time = now - timedelta(minutes=15)
    current_hour = target_time.hour
    
    selected_hour = None
    for bt in reversed(base_times):
        if current_hour >= bt:
            selected_hour = bt
            break
            
    if selected_hour is None:
        base_date = (target_time - timedelta(days=1)).strftime("%Y%m%d")
        base_time = "2300"
    else:
        base_date = target_time.strftime("%Y%m%d")
        base_time = f"{selected_hour:02d}00"
        
    return base_date, base_time, now

# 5. 기상청 단기예보 API 호출 함수
@st.cache_data(ttl=600)
def fetch_weather_data(nx, ny, api_key):
    base_date, base_time, _ = get_base_datetime()
    url = "http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst"
    
    params = {
        "serviceKey": requests.utils.unquote(api_key),
        "pageNo": "1",
        "numOfRows": "1000",
        "dataType": "JSON",
        "base_date": base_date,
        "base_time": base_time,
        "nx": nx,
        "ny": ny
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        items = data['response']['body']['items']['item']
        
        parsed = {}
        for item in items:
            f_date = item['fcstDate']
            f_time = item['fcstTime']
            cat = item['category']
            val = item['fcstValue']
            
            if f_date not in parsed:
                parsed[f_date] = {}
            if f_time not in parsed[f_date]:
                parsed[f_date][f_time] = {}
            parsed[f_date][f_time][cat] = val
            
        return parsed, None
    except Exception as e:
        return None, str(e)

# 6. 하이퍼 럭셔리 날씨 이모지 & 문구 변환
def get_sky_info(sky_code, pty_code):
    if pty_code and pty_code != "0":
        pty_map = {
            "1": ("다이아몬드 빗방울 ☔", "☔💎"),
            "2": ("진주빛 진눈깨비 🌨️", "🌨️👑"),
            "3": ("황금 눈꽃송이 ❄️", "❄️✨"),
            "4": ("네온 소나기 🌦️", "🌦️🔥")
        }
        return pty_map.get(pty_code, ("강수 ☔", "☔"))
    
    sky_map = {
        "1": ("빛나는 태양광채 ✨", "☀️👑"),
        "3": ("오로라 구름 조금 ⛅", "⛅💎"),
        "4": ("로열 벨벳 흐림 ☁️", "☁️✨")
    }
    return sky_map.get(sky_code, ("맑음 ✨", "☀️"))

# 7. 메인 UI 렌더링
st.markdown("""
    <div class="queen-header-box">
        <div style="font-size: 1.5rem; margin-bottom: 5px;">👑💎🔥⚡👑⚡🔥💎👑</div>
        <h1 class="queen-title">ULTRA ROYAL QUEEN WEATHER</h1>
        <div class="queen-subtitle">⚡ 세상에서 가장 눈부시고 압도적인 하이퍼 럭셔리 날씨 예보 ⚡</div>
    </div>
""", unsafe_allow_html=True)

if "kma_api" not in st.secrets:
    st.error("🚨 Streamlit Secrets에 `kma_api` 키가 설정되어 있지 않습니다!")
    st.stop()

api_key = st.secrets["kma_api"]

# 지역(구) 선택
selected_gu = st.selectbox("👑✨ 여왕님이 통치하실 서울의 자치구를 선택하세요 ✨👑", list(SEOUL_DISTRICTS.keys()), index=0)
nx, ny = SEOUL_DISTRICTS[selected_gu]

with st.spinner("⚡ 퀸의 마법 서버에서 초고속으로 날씨 데이터를 강림시키는 중... 💎✨"):
    weather_data, error = fetch_weather_data(nx, ny, api_key)

if error or not weather_data:
    st.error(f"😢 데이터를 불러오지 못했습니다.\n(오류: {error})")
    st.stop()

_, _, now_kst = get_base_datetime()
today_str = now_kst.strftime("%Y%m%d")

# --- [섹션 1] 오늘 날씨 메인 하이퍼 카드 ---
if today_str in weather_data:
    available_times = sorted(weather_data[today_str].keys())
    current_hhmm = now_kst.strftime("%H00")
    closest_time = min(available_times, key=lambda t: abs(int(t) - int(current_hhmm)))
    
    today_info = weather_data[today_str][closest_time]
    tmp = today_info.get("TMP", "-")
    pop = today_info.get("POP", "0")
    reh = today_info.get("REH", "-")
    wsd = today_info.get("WSD", "-")
    sky_text, sky_emoji = get_sky_info(today_info.get("SKY"), today_info.get("PTY"))

    st.markdown(f"""
        <div class="queen-main-card">
            <div style="font-size: 1.4rem; margin-bottom: 10px;">👑💎🔥⚡💎👑💎⚡🔥💎👑</div>
            <div class="queen-badge">⚡ {selected_gu} 실시간 왕실 퀸 예보 ({closest_time[:2]}시) ⚡</div>
            <div class="queen-temp">{sky_emoji} {tmp}°C</div>
            <div><span class="queen-sky">{sky_text}</span></div>
            <div><span class="queen-pop">💧 강수확률 {pop}% ⚡</span></div>
            <div style="margin-top: 15px;">
                <span class="queen-sub">💦 습도 {reh}% &nbsp;🔥&nbsp; 🍃 바람 {wsd}m/s</span>
            </div>
            <div style="font-size: 1.3rem; margin-top: 15px;">👑💎🔥⚡👑⚡🔥💎👑</div>
        </div>
    """, unsafe_allow_html=True)

# --- [섹션 2] 오늘부터 3일간 시간대별 예보 (탭) ---
st.markdown("""
    <div style="text-align: center; margin: 20px 0;">
        <span style="background: linear-gradient(90deg, #3a0020, #1a0010); border: 3px solid #ffd700; color: #ffd700; padding: 10px 30px; border-radius: 30px; font-size: 1.35rem; font-weight: 900; box-shadow: 0 0 25px #ff007f;">
            👑 3일간 하이퍼 럭셔리 타임라인 👑
        </span>
    </div>
""", unsafe_allow_html=True)

target_dates = [now_kst + timedelta(days=i) for i in range(3)]
tab_labels = [
    f"🔥 오늘 ({target_dates[0].strftime('%m/%d')})",
    f"⚡ 내일 ({target_dates[1].strftime('%m/%d')})",
    f"👑 모레 ({target_dates[2].strftime('%m/%d')})"
]

tabs = st.tabs(tab_labels)

time_slots = [
    ("🌅 아침 (09시)", "0900"),
    ("☀️ 정오 (12시)", "1200"),
    ("🌙 저녁 (18시)", "1800")
]

for idx, tab in enumerate(tabs):
    with tab:
        date_key = target_dates[idx].strftime("%Y%m%d")
        cols = st.columns(3)
        
        for col_idx, (slot_name, target_time) in enumerate(time_slots):
            with cols[col_idx]:
                if date_key in weather_data and target_time in weather_data[date_key]:
                    info = weather_data[date_key][target_time]
                    s_tmp = info.get("TMP", "-")
                    s_pop = info.get("POP", "0")
                    s_reh = info.get("REH", "-")
                    s_wsd = info.get("WSD", "-")
                    s_sky, s_emoji = get_sky_info(info.get("SKY"), info.get("PTY"))
                    
                    st.markdown(f"""
                        <div class="slot-queen-card">
                            <div class="slot-title">{slot_name}</div>
                            <div style="font-size: 2.5rem; margin: 8px 0; filter: drop-shadow(0 0 10px #ffd700);">{s_emoji}</div>
                            <div class="slot-temp">{s_tmp}°C</div>
                            <div class="slot-main">✨ {s_sky}<br>💧 <b>{pop}%</b></div>
                            <div class="slot-sub">💦 습도 {reh}% · 🍃 {s_wsd}m/s</div>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div class="slot-queen-card" style="opacity: 0.7;">
                            <div class="slot-title">{slot_name}</div>
                            <div style="font-size: 2.2rem; margin: 20px 0;">⏳</div>
                            <div class="slot-main">지나간 시간대<br>⚡</div>
                            <div class="slot-sub">-</div>
                        </div>
                    """, unsafe_allow_html=True)
