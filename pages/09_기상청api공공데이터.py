import streamlit as st
import requests
from datetime import datetime, timedelta
import pytz

# 1. 페이지 설정 및 공주풍 테마 CSS 적용
st.set_page_config(page_title="서울 프린세스 날씨 예보", page_icon="👑", layout="centered")

st.markdown("""
    <style>
    /* 전체 배경 그라데이션 */
    .stApp {
        background: linear-gradient(135deg, #fff0f5 0%, #ffe4e1 100%);
        font-family: 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
    }
    /* 메인 타이틀 스타일 */
    .princess-title {
        text-align: center;
        color: #d81b60;
        font-size: 2.3rem;
        font-weight: 800;
        text-shadow: 2px 2px 4px rgba(216, 27, 96, 0.15);
        margin-bottom: 5px;
    }
    .princess-subtitle {
        text-align: center;
        color: #ad1457;
        font-size: 1rem;
        margin-bottom: 25px;
    }
    /* 오늘 날씨 메인 카드 */
    .today-card {
        background: rgba(255, 255, 255, 0.85);
        border: 2px solid #f8bbd0;
        border-radius: 25px;
        padding: 30px 20px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(233, 30, 99, 0.12);
        margin-bottom: 25px;
    }
    .today-temp {
        font-size: 4rem;
        font-weight: 900;
        color: #c2185b;
        margin: 10px 0;
    }
    .today-sky {
        font-size: 1.5rem;
        font-weight: 700;
        color: #880e4f;
        margin-bottom: 10px;
    }
    .today-pop {
        font-size: 1.2rem;
        font-weight: 600;
        color: #d81b60;
        background-color: #fce4ec;
        display: inline-block;
        padding: 5px 15px;
        border-radius: 15px;
        margin-bottom: 15px;
    }
    .today-sub {
        font-size: 0.9rem;
        color: #7b1fa2;
        opacity: 0.85;
    }
    /* 시간대별(아침/정오/저녁) 미니 카드 */
    .slot-card {
        background: rgba(255, 255, 255, 0.9);
        border: 1.5px solid #f48fb1;
        border-radius: 20px;
        padding: 20px 10px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(233, 30, 99, 0.08);
    }
    .slot-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #ad1457;
        margin-bottom: 8px;
    }
    .slot-temp {
        font-size: 2rem;
        font-weight: 800;
        color: #d81b60;
        margin: 5px 0;
    }
    .slot-main {
        font-size: 1rem;
        font-weight: 600;
        color: #4a148c;
        margin-bottom: 8px;
    }
    .slot-sub {
        font-size: 0.8rem;
        color: #880e4f;
        opacity: 0.8;
    }
    /* 탭 스타일 꾸미기 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        justify-content: center;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #fce4ec;
        border-radius: 15px 15px 0 0;
        color: #ad1457;
        font-weight: 700;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #f06292 !important;
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

# 2. 서울시 25개 자치구 기상청 격자 좌표 (nx, ny)
SEOUL_DISTRICTS = {
    "강남구": (61, 126), "강동구": (62, 126), "강북구": (61, 128), "강서구": (58, 126),
    "관악구": (59, 125), "광진구": (62, 126), "구로구": (58, 125), "금천구": (59, 124),
    "노원구": (61, 129), "도봉구": (61, 129), "동대문구": (61, 127), "동작구": (59, 125),
    "마포구": (59, 127), "서대문구": (59, 127), "서초구": (61, 125), "성동구": (61, 127),
    "성북구": (61, 127), "송파구": (62, 126), "양천구": (58, 126), "영등포구": (58, 126),
    "용산구": (60, 126), "은평구": (59, 127), "종로구": (60, 127), "중구": (60, 127),
    "중랑구": (62, 128)
}

# 3. 기상청 발표 시각 계산 함수 (한국 표준시 기준)
def get_base_datetime():
    kst = pytz.timezone('Asia/Seoul')
    now = datetime.now(kst)
    # 단기예보 발표 시각 (02, 05, 08, 11, 14, 17, 20, 23시)
    base_times = [2, 5, 8, 11, 14, 17, 20, 23]
    
    # API 제공 시간(발표 후 약 10분 뒤)을 고려하여 안전하게 15분 빼서 계산
    target_time = now - timedelta(minutes=15)
    current_hour = target_time.hour
    
    selected_hour = None
    for bt in reversed(base_times):
        if current_hour >= bt:
            selected_hour = bt
            break
            
    if selected_hour is None:
        # 자정~02:15 사이일 경우 전날 23시 발표 데이터 사용
        base_date = (target_time - timedelta(days=1)).strftime("%Y%m%d")
        base_time = "2300"
    else:
        base_date = target_time.strftime("%Y%m%d")
        base_time = f"{selected_hour:02d}00"
        
    return base_date, base_time, now

# 4. 기상청 단기예보 API 호출 함수 (10분간 캐싱하여 빠른 속도 유지)
@st.cache_data(ttl=600)
def fetch_weather_data(nx, ny, api_key):
    base_date, base_time, _ = get_base_datetime()
    url = "http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst"
    
    params = {
        "serviceKey": requests.utils.unquote(api_key), # 인코딩/디코딩 키 모두 대응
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
        
        # 날짜별 -> 시간별 -> 카테고리별로 데이터 정리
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

# 5. 날씨 상태 텍스트 및 공주풍 이모지 변환 함수
def get_sky_info(sky_code, pty_code):
    # PTY(강수형태): 0없음, 1비, 2비/눈, 3눈, 4소나기
    if pty_code and pty_code != "0":
        pty_map = {
            "1": ("비 내림", "☔"),
            "2": ("비 또는 눈", "🌨️"),
            "3": ("눈 내림", "❄️"),
            "4": ("소나기", "🌦️")
        }
        return pty_map.get(pty_code, ("강수", "☔"))
    
    # SKY(하늘상태): 1맑음, 3구름많음, 4흐림
    sky_map = {
        "1": ("화창하고 맑음", "✨☀️"),
        "3": ("구름 조금 많음", "⛅"),
        "4": ("포근하게 흐림", "☁️")
    }
    return sky_map.get(sky_code, ("맑음", "☀️"))

# 6. UI 렌더링 시작
st.markdown('<div class="princess-title">👑 서울 프린세스 날씨 예보 🌸</div>', unsafe_allow_html=True)
st.markdown('<div class="princess-subtitle">오늘 외출하기 전에 반짝이는 날씨를 확인해 보세요 ✨</div>', unsafe_allow_html=True)

# Secrets에서 API 키 불러오기
if "kma_api" not in st.secrets:
    st.error("🚨 Streamlit Secrets에 `kma_api` 키가 설정되어 있지 않습니다. 설정에서 키를 추가해 주세요!")
    st.stop()

api_key = st.secrets["kma_api"]

# 지역(구) 선택 드롭다운
selected_gu = st.selectbox("🏰 어느 구의 날씨를 알아볼까요?", list(SEOUL_DISTRICTS.keys()), index=0)
nx, ny = SEOUL_DISTRICTS[selected_gu]

with st.spinner("요정들이 기상청에서 날씨 정보를 가져오는 중... 🪄"):
    weather_data, error = fetch_weather_data(nx, ny, api_key)

if error or not weather_data:
    st.error(f"날씨 데이터를 불러오지 못했어요 😢 잠시 후 다시 시도해 주세요.\n(오류 내용: {error})")
    st.stop()

_, _, now_kst = get_base_datetime()
today_str = now_kst.strftime("%Y%m%d")

# --- [섹션 1] 오늘 날씨 크게 보여주기 ---
if today_str in weather_data:
    # 현재 시각과 가장 가까운 예보 시간 찾기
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
            <div style="font-size: 1.1rem; color: #ad1457; font-weight: 700;">💖 오늘의 {selected_gu} 날씨 ({closest_time[:2]}시 기준)</div>
            <div class="today-temp">{sky_emoji} {tmp}°C</div>
            <div class="today-sky">{sky_text}</div>
            <div class="today-pop">💧 강수확률 {pop}%</div>
            <div class="today-sub">💦 습도 {reh}% &nbsp;|&nbsp; 🍃 풍속 {wsd}m/s</div>
        </div>
    """, unsafe_allow_html=True)

# --- [섹션 2] 오늘부터 3일간 아침, 정오, 저녁 예보 (탭 구성) ---
st.markdown("### 🎀 3일간 시간대별 예보")

target_dates = [now_kst + timedelta(days=i) for i in range(3)]
tab_labels = [
    f"🌷 오늘 ({target_dates[0].strftime('%m/%d')})",
    f"🌸 내일 ({target_dates[1].strftime('%m/%d')})",
    f"🌺 모레 ({target_dates[2].strftime('%m/%d')})"
]

tabs = st.tabs(tab_labels)

# 아침(09시), 정오(12시), 저녁(18시) 매핑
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
                            <div style="font-size: 2rem; margin: 5px 0;">{s_emoji}</div>
                            <div class="slot-temp">{s_tmp}°C</div>
                            <div class="slot-main">{s_sky}<br>💧 {s_pop}%</div>
                            <div class="slot-sub">습도 {s_reh}% · 풍속 {s_wsd}m/s</div>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    # 이미 지난 시간대(예: 저녁에 접속했을 때 오늘 아침/정오 데이터) 처리
                    st.markdown(f"""
                        <div class="slot-card" style="opacity: 0.6;">
                            <div class="slot-title">{slot_name}</div>
                            <div style="font-size: 2rem; margin: 15px 0;">🕰️</div>
                            <div class="slot-main">지나간 시간이에요</div>
                            <div class="slot-sub">-</div>
                        </div>
                    """, unsafe_allow_html=True)
