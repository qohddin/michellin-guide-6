# =============================================================
#  [팀원 페이지 ①]  부산 미슐랭 식당 위치 & 별점 상세 지도 페이지
#
#  - 실행 방법: python -m streamlit run app.py
#  - 필요 라이브러리: streamlit, pandas, folium, streamlit-folium, plotly
# =============================================================
import folium
import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_folium import st_folium

# ✏️ 1. 페이지 정보 (본인 이름·학과·학번으로 수정하세요) ------------
PAGE_TITLE = "부산 미슐랭 식당 위치 & 별점 지도"
MY_NAME = "작성자 : 권도영 (불어불문학과, 202602153)"
# ✏️ 2. 사용할 열 이름 ------------------------------------------
GROUP_COL = "행정구"
GRADE_COL = "미쉐린등급"
STAR_COL = "미쉐린별점"
PRICE_COL = "가격티어"
PRICE_LABEL_COL = "가격대_구분"
LAT_COL = "위도"
LON_COL = "경도"

PRICE_LABELS = {
    "₩": "1단계 · 가성비 (1만 원대)",
    "₩₩": "2단계 · 중간 가격대 (2~4만 원대)",
    "₩₩₩": "3단계 · 고급 다이닝 (코스·육류)",
    "₩₩₩₩": "4단계 · 최고급 파인다이닝 (10만 원대~)",
}
# -------------------------------------------------------------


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


def inject_page_style():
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
        .sub-hero {
            background: radial-gradient(circle at 90% 20%, rgba(184, 29, 36, 0.38) 0%, rgba(20, 20, 24, 0) 55%),
                        linear-gradient(135deg, #121215 0%, #23191E 100%);
            border: 1px solid rgba(197, 160, 89, 0.35);
            padding: 1.8rem 2.2rem;
            border-radius: 18px;
            color: #FFFFFF;
            margin-bottom: 1.4rem;
            box-shadow: 0 14px 32px rgba(18, 18, 21, 0.12);
        }
        .sub-hero-eyebrow {
            font-family: 'Cormorant Garamond', Georgia, serif;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.18em;
            color: #E5C886;
            margin-bottom: 0.35rem;
        }
        .sub-hero-title {
            font-size: 1.75rem;
            font-weight: 800;
            margin: 0;
            letter-spacing: -0.02em;
            color: #FFFFFF;
        }
        .sub-hero-meta {
            font-size: 0.88rem;
            color: rgba(244, 241, 234, 0.78);
            margin-top: 0.45rem;
        }
        .legend-bar {
            background: #FFFFFF;
            border: 1px solid #E6E1D6;
            border-radius: 12px;
            padding: 0.85rem 1.2rem;
            margin-bottom: 0.9rem;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            box-shadow: 0 4px 12px rgba(24, 24, 27, 0.03);
        }
        .pin-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.84rem;
            font-weight: 700;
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


def read_uploaded_csv(uploaded_file):
    """UTF-8 또는 CP949(엑셀) 인코딩 CSV를 안전하게 읽어옵니다."""
    for enc in ("utf-8-sig", "cp949", "utf-8"):
        try:
            uploaded_file.seek(0)
            return pd.read_csv(uploaded_file, encoding=enc)
        except UnicodeDecodeError:
            continue
    uploaded_file.seek(0)
    return pd.read_csv(uploaded_file)


# ✏️ 3. 데이터 정제 및 파생 컬럼 보완 ----------------------------
def clean_data(df):
    df = df.copy()
    required_cols = ["식당명", GROUP_COL, GRADE_COL, "음식대분류", "세부음식종류", "위치(주소)", LAT_COL, LON_COL]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        return None, missing

    for col in ["식당명", GROUP_COL, GRADE_COL, "음식대분류", "세부음식종류", "위치(주소)"]:
        df[col] = df[col].astype(str).str.strip()

    if STAR_COL not in df.columns:
        star_map = {
            "미쉐린 1스타": "⭐ 1스타",
            "빕 구르망": "😋 빕 구르망",
            "선정 레스토랑": "🍽️ 미쉐린 선정",
        }
        df[STAR_COL] = df[GRADE_COL].map(star_map).fillna("🍽️ 미쉐린 선정")
    else:
        df[STAR_COL] = df[STAR_COL].astype(str).str.strip()

    if "등급점수" not in df.columns:
        score_map = {"미쉐린 1스타": 3, "빕 구르망": 2, "선정 레스토랑": 1}
        df["등급점수"] = df[GRADE_COL].map(score_map).fillna(1).astype(int)
    else:
        df["등급점수"] = pd.to_numeric(df["등급점수"], errors="coerce").fillna(1).astype(int)

    if PRICE_COL not in df.columns:
        df[PRICE_COL] = "₩₩"
    else:
        df[PRICE_COL] = df[PRICE_COL].astype(str).str.strip()

    df[PRICE_LABEL_COL] = df[PRICE_COL].map(PRICE_LABELS).fillna("2단계 · 중간 가격대 (2~4만 원대)")

    if "가격수치" not in df.columns:
        df["가격수치"] = df[PRICE_COL].apply(lambda x: max(1, min(4, str(x).count("₩"))))
    else:
        df["가격수치"] = pd.to_numeric(df["가격수치"], errors="coerce").fillna(2).astype(int)

    df[LAT_COL] = pd.to_numeric(df[LAT_COL], errors="coerce")
    df[LON_COL] = pd.to_numeric(df[LON_COL], errors="coerce")
    df = df.dropna(subset=[GROUP_COL, LAT_COL, LON_COL])
    df = df.drop_duplicates(subset=["식당명", "위치(주소)"])
    return df, []


def show_cleaning(raw, df):
    with st.expander("🔍 업로드 데이터 미리보기 및 정제 결과 확인"):
        c1, c2 = st.columns(2)
        c1.metric("정제 전 식당 수", f"{len(raw)}곳")
        c2.metric("정제 후 식당 수", f"{len(df)}곳", delta=len(df) - len(raw))
        preview_df = df[["식당명", STAR_COL, "음식대분류", "세부음식종류", PRICE_LABEL_COL, GROUP_COL, "위치(주소)"]].rename(
            columns={PRICE_LABEL_COL: "가격대"}
        )
        st.dataframe(
            preview_df,
            hide_index=True,
            use_container_width=True,
        )


def build_michelin_map(view):
    """마우스 커서를 올리거나 클릭할 때 별점·가격대·주소 카드가 뜨는 고해상도 Folium 지도를 생성합니다."""
    center_lat = view[LAT_COL].mean()
    center_lon = view[LON_COL].mean()
    zoom = 13 if view[GROUP_COL].nunique() == 1 else 12

    m = folium.Map(location=[center_lat, center_lon], zoom_start=zoom, tiles="CartoDB positron")
    folium.TileLayer("OpenStreetMap", name="일반 도로 지도").add_to(m)

    grade_style = {
        "미쉐린 1스타": ("red", "star", "#B81D24"),
        "빕 구르망": ("orange", "cutlery", "#D97706"),
        "선정 레스토랑": ("blue", "bookmark", "#2563EB"),
    }

    for _, row in view.iterrows():
        grade = row[GRADE_COL]
        marker_color, icon_name, badge_hex = grade_style.get(grade, ("cadetblue", "cutlery", "#3367D6"))
        short_price = row[PRICE_LABEL_COL].split(" (")[0]

        card_inner_html = f"""
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; gap: 6px;">
                <span style="background-color: {badge_hex}; color: white; font-size: 11px;
                             font-weight: bold; padding: 3px 9px; border-radius: 12px; white-space: nowrap;">
                    {row[STAR_COL]}
                </span>
                <span style="font-size: 11.5px; font-weight: bold; color: #374151; background: #F5F2EB;
                             border: 1px solid #E5DEC9; padding: 2px 8px; border-radius: 8px; white-space: nowrap;">
                    {short_price}
                </span>
            </div>
            <div style="font-size: 16.5px; font-weight: 800; color: #18181B; margin-bottom: 7px;
                        border-bottom: 1px solid #E6E1D6; padding-bottom: 5px;">
                {row['식당명']}
            </div>
            <table style="width: 100%; font-size: 12.5px; color: #3F3F46; border-collapse: collapse;">
                <tr>
                    <td style="font-weight: bold; width: 64px; padding: 2.5px 0; color: #78716C;">음식종류</td>
                    <td><b>{row['음식대분류']}</b> · {row['세부음식종류']}</td>
                </tr>
                <tr>
                    <td style="font-weight: bold; padding: 2.5px 0; color: #78716C;">가격수준</td>
                    <td>{row[PRICE_LABEL_COL]}</td>
                </tr>
                <tr>
                    <td style="font-weight: bold; padding: 2.5px 0; color: #78716C;">위치지역</td>
                    <td>부산광역시 {row[GROUP_COL]}</td>
                </tr>
                <tr>
                    <td style="font-weight: bold; padding: 2.5px 0; color: #78716C; vertical-align: top;">도로명주소</td>
                    <td>{row['위치(주소)']}</td>
                </tr>
            </table>
        """

        popup_html = f"""
        <div style="font-family: 'Pretendard', 'Malgun Gothic', sans-serif; width: 280px; line-height: 1.5; padding: 6px;">
            {card_inner_html}
        </div>
        """

        tooltip_html = f"""
        <div style="font-family: 'Pretendard', 'Malgun Gothic', sans-serif; width: 270px; white-space: normal; line-height: 1.45; padding: 4px;">
            {card_inner_html}
            <div style="font-size: 11px; color: #9E7B36; font-weight: 600; margin-top: 6px; padding-top: 4px;
                        border-top: 1px dashed #E6E1D6; text-align: right;">
                클릭하면 카드를 고정해 볼 수 있습니다
            </div>
        </div>
        """

        folium.Marker(
            location=[row[LAT_COL], row[LON_COL]],
            popup=folium.Popup(popup_html, max_width=320),
            tooltip=folium.Tooltip(tooltip_html),
            icon=folium.Icon(color=marker_color, icon=icon_name, prefix="glyphicon"),
        ).add_to(m)

    folium.LayerControl(position="topright").add_to(m)
    return m


def main():
    inject_page_style()
    render_sidebar_brand()
    st.markdown(
        f"""
        <div class="sub-hero">
            <div class="sub-hero-eyebrow">GEOSPATIAL EXPLORER · PAGE 01</div>
            <h2 class="sub-hero-title">📍 {PAGE_TITLE}</h2>
            <div class="sub-hero-meta">{MY_NAME}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ✏️ 0. CSV 파일 업로드 칸 ------------------------------------
    section_header("STEP 01 · DATA IMPORT", "부산 미슐랭 식당 데이터 불러오기", "busan_michelin_restaurants-v3.csv 파일을 업로드하면 지도가 즉시 생성됩니다.")
    uploaded_file = st.file_uploader(
        "busan_michelin_restaurants-v3.csv 파일을 드래그하거나 선택하세요",
        type=["csv"],
        key="map_csv_uploader",
    )

    if uploaded_file is not None:
        raw = read_uploaded_csv(uploaded_file)
        st.session_state["shared_michelin_raw"] = raw
    elif "shared_michelin_raw" in st.session_state:
        raw = st.session_state["shared_michelin_raw"]
        st.success("✅ 다른 페이지에서 업로드한 CSV 데이터가 자동으로 연결되었습니다.")
    else:
        st.info("👆 위 업로드 영역에 `busan_michelin_restaurants-v3.csv` 파일을 넣으면 별점과 위치 지도가 나타납니다.")
        return

    df, missing_cols = clean_data(raw)
    if missing_cols:
        st.error(f"CSV 파일에 필요한 열이 없습니다: {', '.join(missing_cols)}")
        return

    show_cleaning(raw, df)

    # ✏️ 4. 기능: 행정구 · 미쉐린 등급 · 가격대 · 식당명 검색 필터 ------
    section_header("STEP 02 · CURATED FILTER", "행정구 · 미쉐린 등급 · 가격대 · 메뉴 검색", "원하는 조건을 조합해 지도에 표시할 식당을 정교하게 필터링합니다.")
    col_f1, col_f2, col_f3 = st.columns([1.1, 1.1, 1.3])

    all_districts = sorted(df[GROUP_COL].unique())
    all_grades = ["미쉐린 1스타", "빕 구르망", "선정 레스토랑"]
    ordered_price_labels = list(PRICE_LABELS.values())
    available_price_labels = [p for p in ordered_price_labels if p in df[PRICE_LABEL_COL].unique()]

    with col_f1:
        selected_districts = st.multiselect(
            "행정구 선택",
            all_districts,
            default=all_districts,
        )
    with col_f2:
        selected_grades = st.multiselect(
            "미쉐린 등급(별점) 선택",
            all_grades,
            default=all_grades,
        )
    with col_f3:
        selected_price_labels = st.multiselect(
            "가격대 선택 (1단계 ~ 4단계)",
            available_price_labels,
            default=available_price_labels,
        )

    search_keyword = st.text_input(
        "🔍 식당명 또는 세부 메뉴 검색 (예: 국밥, 스시, 모리, 파스타)",
        placeholder="검색어를 입력하면 해당 식당만 지도에 표시됩니다...",
    ).strip()

    if not selected_districts or not selected_grades or not selected_price_labels:
        st.warning("행정구, 미쉐린 등급, 가격대를 각각 하나 이상 골라 주세요.")
        return

    view = df[
        df[GROUP_COL].isin(selected_districts)
        & df[GRADE_COL].isin(selected_grades)
        & df[PRICE_LABEL_COL].isin(selected_price_labels)
    ]

    if search_keyword:
        mask = (
            view["식당명"].str.contains(search_keyword, case=False, na=False)
            | view["세부음식종류"].str.contains(search_keyword, case=False, na=False)
            | view["위치(주소)"].str.contains(search_keyword, case=False, na=False)
        )
        view = view[mask]

    if view.empty:
        st.info("선택한 조건에 해당하는 미슐랭 식당이 없습니다. 필터 조건이나 검색어를 조정해 보세요.")
        return

    # 요약 KPI 카드
    district_counts = (
        view.groupby(GROUP_COL)
        .size()
        .reset_index(name="식당수")
        .sort_values("식당수", ascending=False)
    )
    top = district_counts.iloc[0]
    avg_score = view["등급점수"].mean()

    st.write("")
    m1, m2, m3 = st.columns(3)
    m1.metric("검색된 미슐랭 식당", f"{len(view)}곳")
    m2.metric("최다 밀집 행정구", f"{top[GROUP_COL]} ({top['식당수']}곳)")
    m3.metric("평균 미쉐린 등급점수", f"{avg_score:.2f} / 3.00점")

    # ✏️ 5. 커서를 올리거나 클릭 시 별점과 기본정보 카드가 뜨는 상세 지도
    section_header("STEP 03 · INTERACTIVE MAP", "부산 미슐랭 식당 상세 지도", "지도 핀에 커서를 올리거나 클릭하면 별점, 가격 단계, 도로명 주소 카드가 나타납니다.")
    st.markdown(
        """
        <div class="legend-bar">
            <div style="display: flex; flex-wrap: wrap; gap: 8px; align-items: center;">
                <span style="font-weight: 700; font-size: 0.88rem; color: #3F3F46; margin-right: 4px;">지도 핀 범례</span>
                <span class="pin-pill" style="background: #FDF2F2; color: #B81D24; border: 1px solid #F5D0D2;">🔴 미쉐린 1스타 (⭐)</span>
                <span class="pin-pill" style="background: #FFFBEB; color: #B45309; border: 1px solid #FDE68A;">🟠 빕 구르망 (😋)</span>
                <span class="pin-pill" style="background: #EFF6FF; color: #1D4ED8; border: 1px solid #BFDBFE;">🔵 선정 레스토랑 (🍽️)</span>
            </div>
            <span style="font-size: 0.82rem; color: #78716C;">우측 상단 레이어 버튼으로 지도 배경 전환 가능</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    michelin_map = build_michelin_map(view)
    st_folium(michelin_map, height=560, use_container_width=True, returned_objects=[])

    section_header("STEP 04 · REGIONAL ANALYTICS", "행정구별 미슐랭 식당 분포 비교")
    bar_district = px.bar(
        district_counts.sort_values("식당수", ascending=True),
        x="식당수",
        y=GROUP_COL,
        orientation="h",
        text="식당수",
        color_discrete_sequence=["#B81D24"],
    )
    bar_district.update_traces(texttemplate="%{text}곳", textposition="outside", marker_line_width=0)
    bar_district.update_layout(
        height=380,
        margin=dict(t=15, b=20, l=10, r=45),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(title="등재 식당 수(곳)", gridcolor="#EBE6DC", zeroline=False),
        yaxis=dict(title="", tickfont=dict(size=13, color="#18181B")),
    )
    st.plotly_chart(bar_district, use_container_width=True)

    section_header("STEP 05 · CURATED DIRECTORY", "선택한 미슐랭 식당 별점 · 상세 정보 목록")
    table_view = view[["식당명", STAR_COL, "등급점수", "음식대분류", "세부음식종류", PRICE_LABEL_COL, GROUP_COL, "위치(주소)"]].rename(
        columns={PRICE_LABEL_COL: "가격대"}
    )
    st.dataframe(
        table_view,
        hide_index=True,
        use_container_width=True,
        column_config={
            "등급점수": st.column_config.ProgressColumn(
                "등급 지수",
                help="선정 레스토랑(1) · 빕 구르망(2) · 1스타(3)",
                min_value=0,
                max_value=3,
                format="%d점",
            ),
        },
    )

    # ✏️ 6. 지도와 차트에서 알게 된 점 ----------------------------
    section_header("KEY INSIGHTS · 데이터 인사이트", "지도와 데이터에서 알게 된 점")
    st.markdown(
        """
        <div class="luxury-callout">
            <div class="luxury-callout-tag">GEOSPATIAL INSIGHT · 공간 분포 분석</div>
            <p class="luxury-callout-text">
                부산 미슐랭 가이드 식당 55곳 중 <b>39곳(70.9%)</b>이 <b>수영구(20곳)</b>와 <b>해운대구(19곳)</b>에 집중되어 있으며,
                특히 최고 등급인 <b>미쉐린 1스타 식당 4곳</b>은 모두 해운대구(3곳)와 수영구(1곳) 해안 미식 상권에 자리하고 있습니다.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


main()
