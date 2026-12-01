import streamlit as st
from google import genai

# 페이지 기본 설정
st.set_page_config(page_title="AI 교육 소감문 작성기", page_icon="✍️", layout="wide")

# 스타일 커스터마이징
st.markdown("""
    <style>
    .stCheckbox { margin-bottom: -10px; }
    </style>
""", unsafe_allow_html=True)

# Gemini 클라이언트 초기화 (Streamlit Secrets에서 키 불러오기)
try:
    API_KEY = st.secrets["gemini_api"]
    client = genai.Client(api_key=API_KEY)
except KeyError:
    st.error("Streamlit Secrets에 'gemini_api' 키가 설정되지 않았습니다.")
    st.stop()
except Exception as e:
    st.error(f"API 초기화 오류: {e}")
    st.stop()

# 현재 API 키로 사용 가능한 모델 자동 탐색 함수
@st.cache_resource
def get_available_model():
    preferred_models = [
        "gemini-2.5-flash",
        "gemini-2.0-flash",
        "gemini-1.5-flash",
        "gemini-2.5-pro",
        "gemini-1.5-pro",
    ]
    try:
        available = []
        for m in client.models.list():
            name = m.name.replace("models/", "")
            available.append(name)
        
        for pref in preferred_models:
            if pref in available:
                return pref
        
        # 우선순위 목록에 없으면 'gemini'가 포함된 첫 번째 텍스트 생성 모델 반환
        for name in available:
            if "gemini" in name and "embedding" not in name and "imagen" not in name:
                return name
    except Exception:
        pass
    return "gemini-2.0-flash"

ACTIVE_MODEL = get_available_model()

# 단어 데이터 정의
WORDS_DATA = {
    "1. 배움과 깨달음 (활동 내용 요약 시)": {
        "깨달음": "몰랐던 사실이나 이치를 알게 됨",
        "통찰": "사물이나 현상을 꿰뚫어 보는 힘",
        "시야": "사물을 보거나 생각하는 범위 (예: 시야가 넓어지다)",
        "관점": "사물이나 현상을 관찰할 때의 태도나 방향",
        "지평": "전망이나 가능성의 범위 (예: 새로운 지평을 열다)",
        "접점": "서로 닿거나 연결되는 지점",
        "함양": "능력이나 품성 등을 기르고 닦음"
    },
    "2. 성장과 변화 (느낀 점 강조 시)": {
        "성장": "몸이나 마음이 자라 성숙해짐",
        "도약": "더 높은 단계로 발전함",
        "전환점": "다른 방향이나 상태로 바뀌는 계기",
        "원동력": "어떤 일을 해 나가는 데 바탕이 되는 힘",
        "자양분": "성장이나 발전에 도움이 되는 요소",
        "발돋움": "더 나은 상태로 나아가기 위한 준비나 시작",
        "성찰": "자기의 마음을 반성하고 살핌"
    },
    "3. 긍정적 감정과 태도 (분위기 및 소회 표현 시)": {
        "보람": "어떤 일을 한 뒤에 얻어지는 좋은 결과나 만족감",
        "뿌듯함": "벅찬 감동이나 만족감으로 가슴이 가득 찬 느낌",
        "감회": "지나간 일을 돌이켜보며 느끼는 감정",
        "열정": "어떤 일에 열렬한 애정을 가지고 열중하는 마음",
        "유대감": "서로 밀접하게 연결되어 있다는 느낌",
        "시너지": "여럿이 함께할 때 내는 더 큰 효과",
        "뜻깊다": "의미나 가치가 깊다",
        "값지다": "매우 귀중하고 가치가 있다"
    },
    "4. 다짐과 미래 계획 (마무리 문단 작성 시)": {
        "정진": "뜻한 바를 향해 힘써 나아감",
        "실천": "생각한 바를 실제로 행함",
        "적용": "배운 것을 실제 상황에 맞추어 씀",
        "도전": "정면으로 맞서 싸우거나 새로운 일에 뛰어듦",
        "밑거름": "어떤 일을 이루는 데 바탕이 되는 것",
        "이정표": "앞으로 나아갈 방향을 알려주는 기준",
        "발판": "어떤 일을 이루는 데 바탕이 되는 수단이나 기회",
        "기여": "도움이 되도록 이바지함"
    }
}

# 타이틀 영역
st.title("✍️ AI 교육 소감문 작성기")
st.caption(f"핵심 키워드와 간단한 메모만으로 완성도 높은 교육 소감문을 작성해 보세요. (연결된 모델: `{ACTIVE_MODEL}`)")
st.divider()

# 좌우 2단 레이아웃 분할
left_col, right_col = st.columns([1.1, 1], gap="large")

# ==================== [왼쪽 컬럼: 설정 및 단어 선택] ====================
with left_col:
    st.subheader("1️⃣ 기본 정보 및 문체 설정")
    
    col_info1, col_info2, col_info3 = st.columns([2, 1, 1.3])
    with col_info1:
        edu_name = st.text_input("어떤 교육인가요?", placeholder="예: 신입사원 역량 강화 워크숍")
    with col_info2:
        target_length = st.number_input("목표 글자 수 (공백 포함)", min_value=100, max_value=3000, value=500, step=50)
    with col_info3:
        tone = st.selectbox(
            "문체(어조) 선택",
            options=["해라체 (~했다)", "존댓말 (~했습니다)", "보고서체 (~함)"],
            index=0
        )

    st.markdown("---")
    st.subheader("2️⃣ 핵심 단어 선택 (최소 5개 ~ 최대 20개)")
    
    selected_words = []
    for category, words_dict in WORDS_DATA.items():
        with st.expander(category, expanded=True):
            cols = st.columns(2)
            for idx, (word, desc) in enumerate(words_dict.items()):
                with cols[idx % 2]:
                    if st.checkbox(f"**{word}** : {desc}", key=f"chk_{word}"):
                        selected_words.append(word)

    count = len(selected_words)
    if count < 5:
        st.warning(f"현재 **{count}개** 선택됨 (최소 **5개** 이상 선택해 주세요.)")
    elif count > 20:
        st.error(f"현재 **{count}개** 선택됨 (최대 **20개**까지만 선택 가능합니다.)")
    else:
        st.success(f"현재 **{count}개** 선택됨 (작성 가능!) : {', '.join(selected_words)}")

# ==================== [오른쪽 컬럼: 소감 메모 및 결과 출력] ====================
with right_col:
    st.subheader("3️⃣ 나의 간단한 소감 입력")
    user_draft = st.text_area(
        "교육을 들으며 느낀 점, 기억에 남는 내용 등을 자유롭게 적어주세요.",
        height=180,
        placeholder="예: 팀원들과 협업하는 실습이 가장 기억에 남는다. 처음엔 막막했지만 소통하면서 문제를 해결했고, 앞으로 현업에서도 배운 툴을 적극 활용해 보고 싶다."
    )

    is_valid = (5 <= count <= 20) and bool(edu_name.strip()) and bool(user_draft.strip())
    generate_btn = st.button("✨ 소감문 생성하기", type="primary", use_container_width=True, disabled=not is_valid)
    
    if not is_valid:
        st.caption("※ 교육명 입력, 단어 5~20개 선택, 간단한 소감 입력이 모두 완료되어야 버튼이 활성화됩니다.")

    st.markdown("---")
    st.subheader("4️⃣ 완성된 소감문")

    if "generated_essay" not in st.session_state:
        st.session_state.generated_essay = ""

    if generate_btn:
        with st.spinner("선택하신 단어를 녹여내어 소감문을 작성하고 있습니다..."):
            try:
                prompt = f"""
                당신은 뛰어난 글쓰기 능력을 갖춘 전문 에디터입니다. 아래 조건에 맞춰 교육 소감문을 작성해 주세요.

                [작성 조건]
                1. 교육명: {edu_name}
                2. 목표 글자 수: 공백 포함 약 {target_length}자 내외 (목표 글자 수에 최대한 가깝게 분량을 조절할 것)
                3. 문체(어조): 반드시 '{tone}'로 일관되게 작성할 것.
                4. 필수 포함 단어 ({len(selected_words)}개): {', '.join(selected_words)}
                   - 위 단어들을 문맥에 맞게 자연스럽게 모두 포함하여 작성하세요. (단어의 기본형이나 자연스러운 활용형 모두 허용)
                5. 사용자 핵심 메모: {user_draft}

                [구성 가이드]
                - 서론(교육 참여 계기 및 전반적 인상), 본론(배움과 깨달음, 느낀 점), 결론(향후 다짐 및 적용 계획)의 흐름이 자연스럽게 이어지도록 문단을 나누어 작성하세요.
                - 불필요한 제목이나 인사말("네, 작성해 드리겠습니다" 등) 없이 오직 소감문 본문만 출력하세요.
                """
                
                response = client.models.generate_content(
                    model=ACTIVE_MODEL,
                    contents=prompt,
                )
                st.session_state.generated_essay = response.text.strip()
                
            except Exception as e:
                st.error(f"소감문 생성 중 오류가 발생했습니다: {e}")

    if st.session_state.generated_essay:
        essay_text = st.session_state.generated_essay
        
        st.info("💡 아래 박스 우측 상단의 **복사 아이콘(📋)**을 누르면 텍스트가 복사됩니다.")
        st.code(essay_text, language=None)
        
        len_with_space = len(essay_text)
        len_without_space = len(essay_text.replace(" ", "").replace("\n", ""))
        
        st.markdown(
            f"📊 **글자 수 확인:** 공백 포함 **{len_with_space}자** (목표: {target_length}자) / 공백 제외 **{len_without_space}자**"
        )
    else:
        st.markdown(
            """
            <div style="background-color: #f8f9fa; padding: 40px; border-radius: 10px; text-align: center; color: #888;">
                왼쪽에서 교육 정보와 단어를 선택하고,<br>위 입력칸에 간단한 소감을 적은 뒤 <b>[소감문 생성하기]</b>를 눌러주세요.
            </div>
            """,
            unsafe_allow_html=True
        )
