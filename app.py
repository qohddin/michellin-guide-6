# =============================================================
#  [메인 페이지]  담당: 팀장
#  실행 방법:  python -m streamlit run app.py
#
#  팀장은 아래 "✏️ 여기만 바꾸세요" 부분의 글자만 바꾸면 됩니다.
# =============================================================
from pathlib import Path

import streamlit as st

# ✏️ 여기만 바꾸세요 ------------------------------------------

# 1) 앱 이름과 한 줄 소개
PROJECT_TITLE = "MICHELIN GUIDE BUSAN"
PROJECT_SUBTITLE = "부산 미쉐린 가이드 맛집 지도 & 미식 데이터 아카이브"
ONE_LINE = "부산 미쉐린 가이드 선정 식당 55곳의 별점·가격대·상세 위치를 인터랙티브 지도로 탐색하고, 음식 분류별 비중을 원그래프와 수치 데이터로 분석하는 디지털 큐레이션 웹 플랫폼입니다."

# 2) 목표 한 문장 (누가 / 무엇을 하려고 / 이 앱을 쓰나요?)
GOAL = "부산 시민과 관광객이 별점·가격대·지역 조건에 맞는 미슐랭 식당을 지도에서 직관적으로 탐색하고, 음식 분류별 분포와 가격 수준을 객관적인 수치로 비교하기 위해 제작했습니다."

# 3) 팀원 소개: (역할, 이름, 학과, 담당 페이지) -> 실제 팀원 이름과 학과로 수정하세요
TEAM = [
    ("팀장", "신태환", "불어불문학과", "메인 홈 & 프로젝트 총괄"),
    ("팀원", "권도영", "불어불문학과", "미슐랭 식당 위치 & 별점 지도"),
    ("팀원", "신지환", "미디어커뮤니케이션", "음식 분류별 원그래프 & 수치 분석"),
]

# 4) 페이지 목록: (파일 경로, 아이콘, 메뉴에 보일 이름, 이 페이지에서 할 수 있는 것)
PAGES = [
    ("pages/1_michelin_map.py", "📍", "미슐랭 식당 위치 & 별점 지도", "CSV 업로드 후 행정구·별점·가격대(1~4단계)·식당명으로 필터링하고, 지도 핀에 커서를 올리거나 클릭해 상세 정보 카드를 확인합니다."),
    ("pages/2_michelin_category.py", "🥧", "음식 분류별 원그래프 & 수치 분석", "CSV 업로드 후 한식·양식·일식·중식 비율을 도넛 원그래프와 등급점수·가격수준 표로 비교하고 오늘의 맛집을 추천받습니다."),
]

# 5) 데이터 출처 (데이터 이름과 어디서 받았는지)
DATA_SOURCES = [
    "부산 미슐랭 가이드 식당 데이터 (busan_michelin_restaurants-v3.csv) · 미쉐린 가이드 부산 및 부산관광포털 비짓부산 공식 등재 기준 정리",
]

# ------------------------------------------------------------


def render_sidebar_brand():
    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 0.6rem 0.6rem 1.1rem 0.6rem; border-bottom: 1px solid rgba(197, 160, 89, 0.25); margin-bottom: 0.8rem;">
                <div style="font-family: 'Cormorant Garamond', Georgia, serif; font-size: 0.78rem; letter-spacing: 0.2em; color: #C5A059 !important; font-weight: 700;">
                    CURATED ARCHIVE
                </div>
                <div style="font-family: 'Cormorant Garamond', Georgia, serif; font-size: 1.45rem; font-weight: 700; color: #FFFFFF !important; line-height: 1.2; margin-top: 2px;">
                    MICHELIN BUSAN
                </div>
                <div style="font-size: 0.78rem; color: #A8A29E !important; margin-top: 4px;">
                    부산 미슐랭 가이드 데이터 대시보드
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def inject_custom_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&display=swap');
        @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');

        html, body, [class*="css"] {
            font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
            color: #18181B;
        }

        /* Streamlit 기본 상단 데코레이션·푸터 숨김 및 여백 최적화 */
        [data-testid="stDecoration"] { display: none !important; }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header[data-testid="stHeader"] {
            background: rgba(250, 248, 245, 0.85) !important;
            backdrop-filter: blur(8px);
        }
        .block-container {
            padding-top: 2.2rem !important;
            padding-bottom: 4rem !important;
            max-width: 1240px;
        }

        /* 럭셔리 다크 옵시디언 사이드바 */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #121215 0%, #1B1A1F 100%) !important;
            border-right: 1px solid rgba(197, 160, 89, 0.28);
        }
        [data-testid="stSidebar"] * {
            color: #F4F1EA !important;
        }
        [data-testid="stSidebarNav"] {
            padding-top: 0.6rem;
        }
        [data-testid="stSidebarNav"] a {
            border-radius: 10px !important;
            padding: 0.55rem 0.85rem !important;
            margin: 0.2rem 0.5rem !important;
            transition: all 0.2s ease;
            border: 1px solid transparent;
        }
        [data-testid="stSidebarNav"] a:hover {
            background: rgba(255, 255, 255, 0.07) !important;
            border-color: rgba(197, 160, 89, 0.3);
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: linear-gradient(90deg, rgba(184, 29, 36, 0.88) 0%, rgba(140, 22, 28, 0.88) 100%) !important;
            border: 1px solid rgba(197, 160, 89, 0.55) !important;
            font-weight: 700 !important;
            box-shadow: 0 4px 14px rgba(184, 29, 36, 0.35);
        }

        /* 에디토리얼 섹션 헤더 */
        .editorial-section {
            margin: 2.1rem 0 1.05rem 0;
            padding-bottom: 0.65rem;
            border-bottom: 1px solid #E4DFD5;
        }
        .editorial-eyebrow {
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            color: #9E7B36;
            margin-bottom: 0.2rem;
        }
        .editorial-title {
            font-size: 1.32rem;
            font-weight: 800;
            color: #18181B;
            letter-spacing: -0.02em;
            margin: 0;
        }
        .editorial-desc {
            font-size: 0.9rem;
            color: #6B665E;
            margin: 0.25rem 0 0 0;
        }

        /* 메트릭 KPI 카드 고급화 */
        [data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #E6E1D6;
            border-top: 3px solid #B81D24;
            border-radius: 14px;
            padding: 1rem 1.2rem;
            box-shadow: 0 6px 20px rgba(24, 24, 27, 0.04);
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.84rem !important;
            font-weight: 600 !important;
            color: #6B665E !important;
        }
        [data-testid="stMetricValue"] {
            font-size: 1.65rem !important;
            font-weight: 800 !important;
            color: #18181B !important;
            letter-spacing: -0.02em;
        }

        /* 파일 업로더 드롭존 커스텀 */
        [data-testid="stFileUploaderDropzone"] {
            background: #FFFFFF !important;
            border: 1.5px dashed #C5A059 !important;
            border-radius: 14px !important;
            padding: 1.2rem !important;
            transition: all 0.2s ease;
        }
        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: #B81D24 !important;
            background: #FFFDFB !important;
        }

        /* 에디토리얼 인사이트 콜아웃 */
        .luxury-callout {
            background: linear-gradient(135deg, #FFFFFF 0%, #F7F4EE 100%);
            border: 1px solid #E4DFD5;
            border-left: 4px solid #C5A059;
            border-radius: 12px;
            padding: 1.15rem 1.4rem;
            margin: 0.8rem 0 1.2rem 0;
            box-shadow: 0 4px 16px rgba(24, 24, 27, 0.03);
        }
        .luxury-callout-tag {
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            color: #9E7B36;
            text-transform: uppercase;
            margin-bottom: 0.3rem;
        }
        .luxury-callout-text {
            font-size: 0.96rem;
            line-height: 1.68;
            color: #27272A;
            margin: 0;
        }

        /* 데이터프레임 컨테이너 라운딩 */
        [data-testid="stDataFrame"] {
            border: 1px solid #E6E1D6;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 14px rgba(24, 24, 27, 0.03);
        }
        </style>

        <style>
        .hero-editorial {
            background: radial-gradient(circle at 85% 20%, rgba(184, 29, 36, 0.42) 0%, rgba(20, 20, 24, 0) 52%),
                        linear-gradient(135deg, #111114 0%, #1C191D 58%, #3B1217 100%);
            border: 1px solid rgba(197, 160, 89, 0.35);
            padding: 2.8rem 3rem;
            border-radius: 20px;
            color: #FFFFFF;
            margin-bottom: 1.8rem;
            box-shadow: 0 20px 45px rgba(17, 17, 20, 0.16);
        }
        .hero-crest {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(197, 160, 89, 0.14);
            border: 1px solid rgba(197, 160, 89, 0.45);
            color: #E5C886;
            padding: 5px 14px;
            border-radius: 999px;
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 0.82rem;
            font-weight: 700;
            letter-spacing: 0.18em;
            margin-bottom: 1rem;
        }
        .hero-serif-title {
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 3.1rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            line-height: 1.08;
            color: #FFFFFF;
            margin: 0 0 0.45rem 0;
        }
        .hero-ko-subtitle {
            font-size: 1.25rem;
            font-weight: 700;
            color: #F3EFE6;
            margin: 0 0 0.9rem 0;
            letter-spacing: -0.01em;
        }
        .hero-gold-rule {
            width: 64px;
            height: 2px;
            background: linear-gradient(90deg, #C5A059, #B81D24);
            margin-bottom: 1rem;
        }
        .hero-body {
            font-size: 0.98rem;
            color: rgba(244, 241, 234, 0.84);
            line-height: 1.72;
            max-width: 820px;
            margin: 0;
        }
        .lux-kpi {
            background: #FFFFFF;
            border: 1px solid #E6E1D6;
            border-top: 3px solid #C5A059;
            border-radius: 16px;
            padding: 1.35rem 1.3rem;
            text-align: center;
            box-shadow: 0 8px 24px rgba(24, 24, 27, 0.04);
            transition: transform 0.22s ease, box-shadow 0.22s ease;
        }
        .lux-kpi:hover {
            transform: translateY(-3px);
            box-shadow: 0 12px 28px rgba(24, 24, 27, 0.08);
        }
        .lux-kpi-label {
            font-size: 0.85rem;
            font-weight: 700;
            color: #57534E;
            margin-bottom: 0.35rem;
        }
        .lux-kpi-num {
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 2.35rem;
            font-weight: 700;
            color: #18181B;
            line-height: 1.1;
            margin-bottom: 0.3rem;
        }
        .lux-kpi-sub {
            font-size: 0.78rem;
            color: #8C857B;
        }
        .team-card {
            background: #FFFFFF;
            border: 1px solid #E6E1D6;
            border-radius: 16px;
            padding: 1.35rem 1.4rem;
            box-shadow: 0 6px 20px rgba(24, 24, 27, 0.03);
            height: 100%;
        }
        .team-role {
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            color: #B81D24;
            margin-bottom: 0.35rem;
        }
        .team-name {
            font-size: 1.15rem;
            font-weight: 800;
            color: #18181B;
            margin-bottom: 0.2rem;
        }
        .team-major {
            font-size: 0.85rem;
            color: #78716C;
            margin-bottom: 0.7rem;
            padding-bottom: 0.65rem;
            border-bottom: 1px solid #F0ECE3;
        }
        .team-task {
            font-size: 0.88rem;
            font-weight: 600;
            color: #3F3F46;
        }
        .nav-feature-card {
            background: #FFFFFF;
            border: 1px solid #E6E1D6;
            border-left: 4px solid #B81D24;
            border-radius: 16px;
            padding: 1.35rem 1.6rem;
            margin-bottom: 0.9rem;
            box-shadow: 0 6px 20px rgba(24, 24, 27, 0.03);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .nav-feature-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 12px 26px rgba(184, 29, 36, 0.08);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def section_header(eyebrow, title, desc=None):
    desc_html = f'<p class="editorial-desc">{desc}</p>' if desc else ""
    st.markdown(
        f"""
        <div class="editorial-section">
            <div class="editorial-eyebrow">{eyebrow}</div>
            <h3 class="editorial-title">{title}</h3>
            {desc_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_header():
    inject_custom_css()
    render_sidebar_brand()
    st.markdown(
        f"""
        <div class="hero-editorial">
            <div class="hero-crest">★ &nbsp; MICHELIN GUIDE · BUSAN EDITION &nbsp; ★</div>
            <h1 class="hero-serif-title">{PROJECT_TITLE}</h1>
            <div class="hero-ko-subtitle">{PROJECT_SUBTITLE}</div>
            <div class="hero-gold-rule"></div>
            <p class="hero-body">{ONE_LINE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    stats = [
        ("전체 등재 레스토랑", "55", "부산 10개 행정구 분포"),
        ("⭐ 미쉐린 1스타", "04", "그린 스타 1곳 포함"),
        ("😋 빕 구르망", "20", "합리적 가격의 훌륭한 요리"),
        ("🍽️ 선정 레스토랑", "31", "미쉐린 공식 추천 다이닝"),
    ]
    for col, (label, num, sub) in zip([c1, c2, c3, c4], stats):
        with col:
            st.markdown(
                f"""
                <div class="lux-kpi">
                    <div class="lux-kpi-label">{label}</div>
                    <div class="lux-kpi-num">{num}</div>
                    <div class="lux-kpi-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        f"""
        <div class="luxury-callout" style="margin-top: 1.4rem;">
            <div class="luxury-callout-tag">PROJECT VISION · 기획 의도</div>
            <p class="luxury-callout-text">{GOAL}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_team():
    section_header("CURATION TEAM · 제작진", "팀원 소개 및 역할 분담", "각 팀원이 담당한 데이터 분석 및 시각화 페이지입니다.")
    cols = st.columns(len(TEAM))
    for col, (role, name, major, task) in zip(cols, TEAM):
        with col:
            st.markdown(
                f"""
                <div class="team-card">
                    <div class="team-role">{role}</div>
                    <div class="team-name">{name}</div>
                    <div class="team-major">{major}</div>
                    <div class="team-task">담당 · {task}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def show_pages():
    section_header(
        "DIRECTORY & GUIDE · 페이지 안내",
        "페이지 구성 및 이용 가이드",
        "왼쪽 사이드바에서 페이지를 선택한 뒤 상단 업로드 영역에 busan_michelin_restaurants-v3.csv 파일을 넣어주세요.",
    )
    for idx, (_, icon, name, desc) in enumerate(PAGES, start=1):
        st.markdown(
            f"""
            <div class="nav-feature-card">
                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 6px;">
                    <span style="font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 700; font-size: 0.85rem;
                                 color: #B81D24; background: #FDF2F2; border: 1px solid #F5D0D2;
                                 padding: 2px 10px; border-radius: 999px;">
                        PAGE 0{idx}
                    </span>
                    <span style="font-size: 1.1rem; font-weight: 800; color: #18181B;">
                        {icon} {name}
                    </span>
                </div>
                <div style="font-size: 0.93rem; color: #52525B; line-height: 1.6;">{desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def show_sources():
    section_header("PROVENANCE · 데이터 출처", "데이터 출처 및 기준")
    for src in DATA_SOURCES:
        st.markdown(
            f"""
            <div style="background: #FFFFFF; border: 1px solid #E6E1D6; border-radius: 12px;
                        padding: 0.95rem 1.25rem; font-size: 0.92rem; color: #3F3F46;">
                📚 &nbsp;{src}
            </div>
            """,
            unsafe_allow_html=True,
        )


def home():
    show_header()
    show_team()
    show_pages()
    show_sources()


# ---------------- 여기부터는 바꾸지 마세요 ----------------
def main():
    st.set_page_config(page_title="MICHELIN GUIDE BUSAN · 맛집 지도 & 분석", page_icon="🍽️", layout="wide")
    here = Path(__file__).resolve().parent
    menu = [st.Page(home, title="메인 홈 · Overview", icon="🏠", default=True)]
    for path, icon, name, _ in PAGES:
        if (here / path).exists():
            menu.append(st.Page(path, title=name, icon=icon))
        else:
            st.sidebar.warning(f"파일이 없어요: {path}")
    st.navigation(menu).run()


main()
