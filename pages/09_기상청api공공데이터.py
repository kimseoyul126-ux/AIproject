import streamlit as st
import requests
from datetime import datetime, timedelta
import pytz

# 1. 페이지 설정
st.set_page_config(page_title="👑✨ 초화려 로열 프린세스 서울 날씨 ✨👑", page_icon="👑", layout="centered")

# 2. 세상에서 제일 화려한 핑크 글리터 & 공주 테마 CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Jua&family=Noto+Sans+KR:wght@500;700;900&display=swap');

    /* 전체 배경: 움직이는 핑크 오로라 + 반짝이 도트 패턴 */
    .stApp {
        background: linear-gradient(-45deg, #ff9a9e, #fecfef, #ff758c, #ff7eb3, #fbc2eb, #ff6ec4);
        background-size: 400% 400%;
        animation: gradientBG 8s ease infinite;
        font-family: 'Jua', 'Noto Sans KR', sans-serif;
        overflow-x: hidden;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* 반짝이는 글리터 오버레이 */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background-image: 
            radial-gradient(#ffffff 2px, transparent 2px),
            radial-gradient(#fff0f6 1.5px, transparent 1.5px),
            radial-gradient(#ffd700 2px, transparent 2px);
        background-size: 70px 70px, 45px 45px, 110px 110px;
        background-position: 0 0, 20px 30px, 50px 60px;
        animation: twinkle 2.5s infinite alternate;
        pointer-events: none;
        z-index: 0;
        opacity: 0.75;
    }

    @keyframes twinkle {
        0% { opacity: 0.35; transform: scale(1); }
        100% { opacity: 0.95; transform: scale(1.02); }
    }

    /* 둥둥 떠다니는 보석/하트 이모지 애니메이션 */
    .floating-gems {
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        pointer-events: none;
        z-index: 1;
        overflow: hidden;
    }
    .gem {
        position: absolute;
        font-size: 2rem;
        animation: floatUp 7s linear infinite;
        opacity: 0.85;
        filter: drop-shadow(0 0 8px #ff1493);
    }
    @keyframes floatUp {
        0% { transform: translateY(105vh) rotate(0deg) scale(0.8); opacity: 0; }
        20% { opacity: 1; }
        80% { opacity: 1; }
        100% { transform: translateY(-10vh) rotate(360deg) scale(1.3); opacity: 0; }
    }

    /* 메인 타이틀: 네온 핑크 광채 + 왕관 효과 */
    .princess-header-box {
        background: linear-gradient(135deg, rgba(255,255,255,0.92), rgba(255,228,242,0.92));
        border: 4px double #ff1493;
        border-radius: 35px;
        padding: 20px 15px;
        text-align: center;
        box-shadow: 0 0 25px #ff69b4, inset 0 0 15px #ffb6c1;
        margin-bottom: 20px;
        position: relative;
        z-index: 2;
    }
    .princess-title {
        font-size: 2.5rem;
        font-weight: 900;
        background: linear-gradient(90deg, #ff007f, #ff69b4, #d500f9, #ff007f);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shineText 3s linear infinite;
        filter: drop-shadow(0 2px 4px rgba(255, 20, 147, 0.3));
        margin: 0;
    }
    @keyframes shineText {
        to { background-position: 200% center; }
    }
    .princess-subtitle {
        color: #c2185b;
        font-size: 1.1rem;
        margin-top: 8px;
        text-shadow: 0 0 5px #fff;
    }

    /* 셀렉트박스(구 선택) 공주풍 커스텀 */
    div[data-baseweb="select"] > div {
        background-color: rgba(255, 255, 255, 0.92) !important;
        border: 3px solid #ff69b4 !important;
        border-radius: 20px !important;
        box-shadow: 0 0 15px rgba(255, 20, 147, 0.4) !important;
        color: #c2185b !important;
        font-weight: bold !important;
    }

    /* 오늘 날씨 초대형 다이아몬드 카드 */
    .today-card {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.95), rgba(255, 224, 240, 0.92));
        border: 4px solid #ff1493;
        border-radius: 35px;
        padding: 35px 20px;
        text-align: center;
        box-shadow: 
            0 0 30px #ff1493,
            0 0 60px #ff69b4,
            inset 0 0 25px #ffc1e3;
        margin-top: 15px;
        margin-bottom: 30px;
        position: relative;
        z-index: 2;
        animation: pulseGlow 2.5s infinite alternate;
    }
    @keyframes pulseGlow {
        0% { box-shadow: 0 0 20px #ff69b4, inset 0 0 15px #ffc1e3; }
        100% { box-shadow: 0 0 40px #ff1493, 0 0 70px #ff80ab, inset 0 0 30px #ffb6c1; }
    }
    .ribbon-badge {
        background: linear-gradient(90deg, #ff1493, #ff69b4, #ff1493);
        color: white;
        padding: 6px 22px;
        border-radius: 30px;
        font-size: 1.15rem;
        display: inline-block;
        box-shadow: 0 4px 15px rgba(255, 20, 147, 0.5);
        border: 2px solid #fff;
        margin-bottom: 10px;
    }
    .today-temp {
        font-size: 4.5rem;
        font-weight: 900;
        color: #ff0066;
        text-shadow: 3px 3px 0px #ffcce0, 0 0 20px #ff69b4;
        margin: 5px 0;
    }
    .today-sky {
        font-size: 1.7rem;
        color: #880e4f;
        background: rgba(255, 255, 255, 0.8);
        border-radius: 20px;
        padding: 5px 15px;
        display: inline-block;
        margin-bottom: 12px;
        border: 2px dashed #ff69b4;
    }
    .today-pop {
        font-size: 1.35rem;
        color: #ffffff;
        background: linear-gradient(45deg, #ff4081, #e040fb);
        display: inline-block;
        padding: 8px 24px;
        border-radius: 25px;
        box-shadow: 0 4px 12px rgba(224, 64, 251, 0.4);
        border: 2px solid #fff;
        margin-bottom: 15px;
    }
    .today-sub {
        font-size: 0.95rem;
        color: #ad1457;
        background: #fff0f5;
        padding: 6px 16px;
        border-radius: 15px;
        display: inline-block;
        border: 1px solid #f48fb1;
    }

    /* 시간대별(아침/정오/저녁) 보석 카드 */
    .slot-card {
        background: linear-gradient(180deg, #ffffff 0%, #ffe6f2 100%);
        border: 3px solid #ff69b4;
        border-radius: 28px;
        padding: 20px 10px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(255, 20, 147, 0.25), inset 0 0 12px #ffb6c1;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        position: relative;
        z-index: 2;
        margin-bottom: 10px;
    }
    .slot-card:hover {
        transform: translateY(-8px) scale(1.03);
        box-shadow: 0 12px 30px rgba(255, 20, 147, 0.55), 0 0 20px #fff;
        border-color: #ff1493;
    }
    .slot-title {
        font-size: 1.2rem;
        color: #ffffff;
        background: linear-gradient(90deg, #ff69b4, #ff1493);
        border-radius: 15px;
        padding: 4px 10px;
        margin-bottom: 10px;
        box-shadow: 0 2px 8px rgba(255, 20, 147, 0.3);
    }
    .slot-temp {
        font-size: 2.3rem;
        color: #ff0066;
        text-shadow: 2px 2px 0px #ffd6e7;
        margin: 5px 0;
    }
    .slot-main {
        font-size: 1.05rem;
        color: #880e4f;
        margin-bottom: 8px;
        line-height: 1.4;
    }
    .slot-sub {
        font-size: 0.8rem;
        color: #c2185b;
        background: rgba(255, 255, 255, 0.85);
        border-radius: 10px;
        padding: 4px;
        border: 1px dotted #ff69b4;
    }

    /* 탭(Tab) 공주풍 리본 버튼화 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        justify-content: center;
        position: relative;
        z-index: 2;
    }
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(180deg, #fff0f6 0%, #ffcce0 100%);
        border: 2px solid #ff69b4;
        border-radius: 20px;
        color: #c2185b;
        font-size: 1.1rem;
        padding: 10px 22px;
        box-shadow: 0 4px 10px rgba(255, 105, 180, 0.3);
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #ff1493, #ff69b4, #ff1493) !important;
        color: #ffffff !important;
        border: 3px solid #ffffff !important;
        box-shadow: 0 0 20px #ff1493 !important;
        transform: scale(1.05);
    }
    </style>

    <!-- 화면을 둥둥 떠다니는 반짝이 보석/하트 파티클 -->
    <div class="floating-gems">
        <div class="gem" style="left: 5%; animation-delay: 0s;">💖</div>
        <div class="gem" style="left: 15%; animation-delay: 2s;">✨</div>
        <div class="gem" style="left: 28%; animation-delay: 4s;">👑</div>
        <div class="gem" style="left: 42%; animation-delay: 1s;">💎</div>
        <div class="gem" style="left: 58%; animation-delay: 3s;">🌸</div>
        <div class="gem" style="left: 72%; animation-delay: 5s;">🎀</div>
        <div class="gem" style="left: 85%; animation-delay: 1.5s;">🦄</div>
        <div class="gem" style="left: 93%; animation-delay: 3.5s;">💫</div>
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

# 6. 초화려 프린세스 날씨 이모지 & 문구 변환
def get_sky_info(sky_code, pty_code):
    if pty_code and pty_code != "0":
        pty_map = {
            "1": ("반짝이는 빗방울 ☔", "☔✨"),
            "2": ("눈꽃과 빗방울 🌨️", "🌨️💎"),
            "3": ("하얀 눈꽃송이 ❄️", "❄️👑"),
            "4": ("깜짝 소나기 🌦️", "🌦️🎀")
        }
        return pty_map.get(pty_code, ("강수 ☔", "☔"))
    
    sky_map = {
        "1": ("햇살 가득 눈부심 ✨", "☀️👑"),
        "3": ("솜사탕 구름 조금 ⛅", "⛅🌸"),
        "4": ("포근한 구름 이불 ☁️", "☁️🎀")
    }
    return sky_map.get(sky_code, ("맑음 ✨", "☀️"))

# 7. 메인 UI 렌더링
st.markdown("""
    <div class="princess-header-box">
        <div style="font-size: 1.5rem;">👑💎✨💖✨💎👑</div>
        <h1 class="princess-title">로열 프린세스 서울 날씨</h1>
        <div class="princess-subtitle">🌸 공주님의 외출을 위한 세상에서 제일 눈부신 일기예보 🎀</div>
    </div>
""", unsafe_allow_html=True)

if "kma_api" not in st.secrets:
    st.error("🚨 Streamlit Secrets에 `kma_api` 키가 설정되어 있지 않아요! 설정에서 마법의 키를 넣어주세요 🪄")
    st.stop()

api_key = st.secrets["kma_api"]

# 지역(구) 선택
selected_gu = st.selectbox("🏰✨ 공주님이 행차하실 서울의 자치구를 선택해 주세요! ✨🏰", list(SEOUL_DISTRICTS.keys()), index=0)
nx, ny = SEOUL_DISTRICTS[selected_gu]

with st.spinner("🪄 요정들이 핑크빛 마법 거울에서 날씨를 불러오는 중... ✨💖"):
    weather_data, error = fetch_weather_data(nx, ny, api_key)

if error or not weather_data:
    st.error(f"😢 마법 거울이 잠시 흐려졌어요! 다시 시도해 주세요.\n(오류: {error})")
    st.stop()

_, _, now_kst = get_base_datetime()
today_str = now_kst.strftime("%Y%m%d")

# --- [섹션 1] 오늘 날씨 초대형 카드 ---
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
        <div class="today-card">
            <div style="font-size: 1.3rem; margin-bottom: 5px;">✨👑🌸💎🎀💎🌸👑✨</div>
            <div class="ribbon-badge">💖 오늘의 {selected_gu} 실시간 왕실 예보 ({closest_time[:2]}시) 💖</div>
            <div class="today-temp">{sky_emoji} {tmp}°C</div>
            <div><span class="today-sky">{sky_text}</span></div>
            <div><span class="today-pop">💧 강수확률 {pop}% ✨</span></div>
            <div style="margin-top: 8px;">
                <span class="today-sub">💦 습도 {reh}% &nbsp;🌸&nbsp; 🍃 산들바람 {wsd}m/s</span>
            </div>
            <div style="font-size: 1.2rem; margin-top: 12px;">🎀💖✨🦄✨💖🎀</div>
        </div>
    """, unsafe_allow_html=True)

# --- [섹션 2] 오늘부터 3일간 아침, 정오, 저녁 예보 (탭) ---
st.markdown("""
    <div style="text-align: center; margin: 15px 0;">
        <span style="background: rgba(255,255,255,0.9); border: 2px solid #ff1493; color: #ff0066; padding: 8px 25px; border-radius: 25px; font-size: 1.3rem; box-shadow: 0 0 15px #ff69b4;">
            👑 3일간 시간대별 반짝이 예보 👑
        </span>
    </div>
""", unsafe_allow_html=True)

target_dates = [now_kst + timedelta(days=i) for i in range(3)]
tab_labels = [
    f"🌷 오늘 ({target_dates[0].strftime('%m/%d')})",
    f"🌸 내일 ({target_dates[1].strftime('%m/%d')})",
    f"🌺 모레 ({target_dates[2].strftime('%m/%d')})"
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
                        <div class="slot-card">
                            <div class="slot-title">{slot_name}</div>
                            <div style="font-size: 2.3rem; margin: 5px 0; filter: drop-shadow(0 0 6px #ff69b4);">{s_emoji}</div>
                            <div class="slot-temp">{s_tmp}°C</div>
                            <div class="slot-main">✨ {s_sky}<br>💧 <b>{s_pop}%</b></div>
                            <div class="slot-sub">💦 습도 {s_reh}% · 🍃 {s_wsd}m/s</div>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div class="slot-card" style="opacity: 0.75;">
                            <div class="slot-title">{slot_name}</div>
                            <div style="font-size: 2.2rem; margin: 18px 0;">🕰️✨</div>
                            <div class="slot-main">이미 지나간<br>반짝이는 시간이에요 💖</div>
                            <div class="slot-sub">-</div>
                        </div>
                    """, unsafe_allow_html=True)
