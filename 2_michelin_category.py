# =============================================================
#  [팀원 페이지 ②]  부산 미슐랭 음식 분류별 원그래프 & 수치 분석 페이지
#
#  - 실행 방법: python -m streamlit run app.py
#  - 필요 라이브러리: streamlit, pandas, plotly
# =============================================================
import pandas as pd
import plotly.express as px
import streamlit as st

# ✏️ 1. 페이지 정보 (본인 이름·학과·학번으로 수정하세요) ------------
PAGE_TITLE = "음식 분류별 원그래프 & 별점·수치 분석"
MY_NAME = "작성자 : 신지환 (미디어커뮤니케이션, 202606239)"

# ✏️ 2. 사용할 열 이름 ------------------------------------------
CATEGORY_COL = "음식대분류"
SUB_COL = "세부음식종류"
GRADE_COL = "미쉐린등급"
STAR_COL = "미쉐린별점"
PRICE_COL = "가격티어"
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
        .tasting-card {
            background: radial-gradient(circle at 95% 15%, rgba(197, 160, 89, 0.14) 0%, rgba(255, 255, 255, 0) 50%),
                        linear-gradient(135deg, #FFFFFF 0%, #FAF6EE 100%);
            border: 1.5px solid #C5A059;
            border-radius: 18px;
            padding: 1.6rem 1.9rem;
            margin-top: 0.9rem;
            box-shadow: 0 12px 30px rgba(158, 123, 54, 0.10);
        }
        .tasting-badge {
            display: inline-block;
            background: #18181B;
            color: #E5C886;
            font-size: 0.82rem;
            font-weight: 700;
            padding: 4px 12px;
            border-radius: 999px;
            margin-bottom: 0.6rem;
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
    required_cols = ["식당명", CATEGORY_COL, SUB_COL, GRADE_COL, "행정구", "위치(주소)"]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        return None, missing

    for col in required_cols:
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

    if "가격수치" not in df.columns:
        df["가격수치"] = df[PRICE_COL].apply(lambda x: max(1, min(4, str(x).count("₩"))))
    else:
        df["가격수치"] = pd.to_numeric(df["가격수치"], errors="coerce").fillna(2).astype(int)

    df = df.dropna(subset=[CATEGORY_COL, SUB_COL])
    df = df.drop_duplicates(subset=["식당명", "위치(주소)"])
    return df, []


def show_cleaning(raw, df):
    with st.expander("🔍 업로드 데이터 미리보기 및 정제 결과 확인"):
        c1, c2 = st.columns(2)
        c1.metric("정제 전 행 수", f"{len(raw)}건")
        c2.metric("정제 후 행 수", f"{len(df)}건", delta=len(df) - len(raw))
        st.dataframe(
            df[["식당명", STAR_COL, CATEGORY_COL, SUB_COL, PRICE_COL, "행정구"]],
            hide_index=True,
            use_container_width=True,
        )


def main():
    inject_page_style()
    render_sidebar_brand()
    st.markdown(
        f"""
        <div class="sub-hero">
            <div class="sub-hero-eyebrow">CULINARY ANALYTICS · PAGE 02</div>
            <h2 class="sub-hero-title">🥧 {PAGE_TITLE}</h2>
            <div class="sub-hero-meta">{MY_NAME}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ✏️ 0. CSV 파일 업로드 칸 ------------------------------------
    section_header("STEP 01 · DATA IMPORT", "부산 미슐랭 식당 데이터 불러오기", "busan_michelin_restaurants-v3.csv 파일을 업로드하면 원그래프와 수치 데이터가 생성됩니다.")
    uploaded_file = st.file_uploader(
        "busan_michelin_restaurants-v3.csv 파일을 드래그하거나 선택하세요",
        type=["csv"],
        key="category_csv_uploader",
    )

    if uploaded_file is not None:
        raw = read_uploaded_csv(uploaded_file)
        st.session_state["shared_michelin_raw"] = raw
    elif "shared_michelin_raw" in st.session_state:
        raw = st.session_state["shared_michelin_raw"]
        st.success("✅ 다른 페이지에서 업로드한 CSV 데이터가 자동으로 연결되었습니다.")
    else:
        st.info("👆 위 업로드 영역에 `busan_michelin_restaurants-v3.csv` 파일을 넣으면 원그래프와 별점·가격 수치 데이터가 나타납니다.")
        return

    df, missing_cols = clean_data(raw)
    if missing_cols:
        st.error(f"CSV 파일에 필요한 열이 없습니다: {', '.join(missing_cols)}")
        return

    show_cleaning(raw, df)

    # ✏️ 4. 기능: 음식 대분류와 미쉐린 등급 필터링 -----------------
    section_header("STEP 02 · CATEGORY & TIER FILTER", "분석할 음식 분류와 미쉐린 등급 선택")
    col1, col2 = st.columns(2)

    category_order = ["한식", "양식", "일식", "중식", "기타(아시안)", "기타(비건)"]
    available_categories = [c for c in category_order if c in df[CATEGORY_COL].unique()]
    extra_categories = [c for c in df[CATEGORY_COL].unique() if c not in available_categories]
    all_categories = available_categories + extra_categories

    with col1:
        selected_categories = st.multiselect(
            f"{CATEGORY_COL} 선택",
            all_categories,
            default=all_categories,
        )
    with col2:
        selected_grade = st.selectbox(
            f"{GRADE_COL} 기준 선택",
            ["전체 등급", "미쉐린 1스타", "빕 구르망", "선정 레스토랑"],
        )

    if not selected_categories:
        st.warning("음식 대분류를 하나 이상 골라 주세요.")
        return

    view = df[df[CATEGORY_COL].isin(selected_categories)]
    if selected_grade != "전체 등급":
        view = view[view[GRADE_COL] == selected_grade]

    if view.empty:
        st.info("선택한 조건에 해당하는 식당 데이터가 없습니다.")
        return

    # ✏️ 5. 음식 분류별 수치 데이터 집계 (식당수, 비율, 등급점수, 가격지수)
    total_count = len(view)
    summary = (
        view.groupby(CATEGORY_COL)
        .agg(
            식당수=("식당명", "count"),
            평균등급점수=("등급점수", "mean"),
            평균가격수준=("가격수치", "mean"),
        )
        .reset_index()
        .sort_values("식당수", ascending=False)
    )
    summary["비율(%)"] = (summary["식당수"] / total_count * 100).round(1)
    summary["평균등급점수"] = summary["평균등급점수"].round(2)
    summary["평균가격수준"] = summary["평균가격수준"].round(2)

    pivot_grade = pd.crosstab(view[CATEGORY_COL], view[GRADE_COL])
    for g in ["미쉐린 1스타", "빕 구르망", "선정 레스토랑"]:
        if g not in pivot_grade.columns:
            pivot_grade[g] = 0
    pivot_grade = pivot_grade[["미쉐린 1스타", "빕 구르망", "선정 레스토랑"]].reset_index()

    numeric_table = pd.merge(summary, pivot_grade, on=CATEGORY_COL)
    numeric_table = numeric_table[
        [CATEGORY_COL, "식당수", "비율(%)", "미쉐린 1스타", "빕 구르망", "선정 레스토랑", "평균등급점수", "평균가격수준"]
    ]

    top_cat = numeric_table.iloc[0]
    st.write("")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("선택 조건 총 식당 수", f"{total_count}곳")
    m2.metric("최다 음식 분류", f"{top_cat[CATEGORY_COL]} ({top_cat['식당수']}곳)")
    m3.metric("최다 분류 점유율", f"{top_cat['비율(%)']}%")
    m4.metric("전체 평균 가격수준", f"{view['가격수치'].mean():.2f} / 4.00")

    # 원그래프 + 등급별 구성 비교 차트 나란히 배치
    section_header("STEP 03 · PROPORTION & GRADE CHARTS", "음식 대분류별 비율 원그래프 & 미쉐린 등급 분포")
    chart_col1, chart_col2 = st.columns(2)

    michelin_palette = ["#B81D24", "#1E1E24", "#C5A059", "#2E6F65", "#5B6B82", "#8C7A6B"]

    with chart_col1:
        pie_fig = px.pie(
            numeric_table,
            names=CATEGORY_COL,
            values="식당수",
            hole=0.45,
            color=CATEGORY_COL,
            color_discrete_sequence=michelin_palette,
            title="음식 대분류별 식당 비율 (도넛 원그래프)",
        )
        pie_fig.update_traces(
            textposition="inside",
            textinfo="label+percent+value",
            textfont_size=13,
            marker=dict(line=dict(color="#FAF8F5", width=2)),
        )
        pie_fig.update_layout(
            height=460,
            margin=dict(t=55, b=20, l=10, r=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Pretendard, sans-serif", color="#18181B"),
            annotations=[dict(text=f"<b>총 {total_count}곳</b>", x=0.5, y=0.5, font_size=17, showarrow=False)],
        )
        st.plotly_chart(pie_fig, use_container_width=True)

    with chart_col2:
        grade_long = numeric_table[[CATEGORY_COL, "미쉐린 1스타", "빕 구르망", "선정 레스토랑"]].melt(
            id_vars=[CATEGORY_COL],
            value_vars=["미쉐린 1스타", "빕 구르망", "선정 레스토랑"],
            var_name="미쉐린등급",
            value_name="등급별_식당수",
        )
        bar_fig = px.bar(
            grade_long,
            x=CATEGORY_COL,
            y="등급별_식당수",
            labels={"등급별_식당수": "식당수(곳)"},
            color="미쉐린등급",
            barmode="stack",
            color_discrete_map={
                "미쉐린 1스타": "#B81D24",
                "빕 구르망": "#C5A059",
                "선정 레스토랑": "#2B3A4A",
            },
            title="음식 대분류별 미쉐린 등급(별점) 구성",
        )
        bar_fig.update_layout(
            height=460,
            margin=dict(t=55, b=20, l=10, r=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Pretendard, sans-serif", color="#18181B"),
            yaxis=dict(gridcolor="#EBE6DC", zeroline=False),
            xaxis=dict(title=""),
        )
        st.plotly_chart(bar_fig, use_container_width=True)

    section_header("STEP 04 · NUMERIC MATRIX", "음식 대분류별 통합 수치 데이터 표")
    st.dataframe(
        numeric_table,
        hide_index=True,
        use_container_width=True,
        column_config={
            "비율(%)": st.column_config.ProgressColumn(
                "점유율(%)",
                min_value=0.0,
                max_value=100.0,
                format="%.1f%%",
            ),
            "평균등급점수": st.column_config.NumberColumn(
                "평균등급점수 (3점만점)",
                format="%.2f점",
            ),
            "평균가격수준": st.column_config.NumberColumn(
                "평균가격수준 (4점만점)",
                format="%.2f",
            ),
        },
    )

    section_header("STEP 05 · SUB-CATEGORY RANKING", "세부 음식 종류별 식당 수 (상위 10개)")
    sub_counts = (
        view.groupby(SUB_COL)
        .size()
        .reset_index(name="식당수(곳)")
        .sort_values("식당수(곳)", ascending=False)
        .head(10)
    )
    sub_fig = px.bar(
        sub_counts.sort_values("식당수(곳)", ascending=True),
        x="식당수(곳)",
        y=SUB_COL,
        orientation="h",
        text="식당수(곳)",
        color_discrete_sequence=["#1E1E24"],
    )
    sub_fig.update_traces(texttemplate="%{text}곳", textposition="outside", marker_line_width=0)
    sub_fig.update_layout(
        height=390,
        margin=dict(t=15, b=20, l=10, r=45),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(title="등재 식당 수(곳)", gridcolor="#EBE6DC", zeroline=False),
        yaxis=dict(title="", tickfont=dict(size=13, color="#18181B")),
    )
    st.plotly_chart(sub_fig, use_container_width=True)

    # 보너스 인터랙티브 기능: 조건 내 미슐랭 맛집 랜덤 추천
    section_header("CHEF'S CURATION · 오늘의 미슐랭 추천", "선택한 조건에서 오늘의 부산 미슐랭 맛집 추천받기")
    if st.button("✨ 미슐랭 식당 랜덤 추천 뽑기", type="primary"):
        pick = view.sample(1).iloc[0]
        st.markdown(
            f"""
            <div class="tasting-card">
                <div class="tasting-badge">{pick[STAR_COL]} &nbsp;·&nbsp; 가격티어 {pick[PRICE_COL]}</div>
                <div style="font-size: 1.55rem; font-weight: 800; color: #18181B; margin: 4px 0 8px 0;">
                    🍽️ {pick['식당명']}
                </div>
                <div style="font-size: 0.96rem; color: #3F3F46; line-height: 1.65;">
                    <b>음식 분류:</b> {pick[CATEGORY_COL]} · {pick[SUB_COL]} &nbsp;&nbsp;|&nbsp;&nbsp;
                    <b>위치 지역:</b> 부산광역시 {pick['행정구']}<br>
                    <b>도로명 주소:</b> {pick['위치(주소)']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ✏️ 6. 차트에서 알게 된 점 ------------------------------------
    section_header("KEY INSIGHTS · 데이터 인사이트", "원그래프와 수치 데이터에서 알게 된 점")
    st.markdown(
        """
        <div class="luxury-callout">
            <div class="luxury-callout-tag">CULINARY INSIGHT · 카테고리 분포 분석</div>
            <p class="luxury-callout-text">
                부산 미슐랭 식당은 <b>한식(22곳, 40.0%)</b>이 가장 큰 비중을 차지하며 빕 구르망과 선정 레스토랑 중심의 합리적 가격대를 보이는 반면,
                <b>양식(13곳, 23.6%)</b>과 <b>일식(11곳, 20.0%)</b>은 미쉐린 1스타 3곳과 파인다이닝·오마카세가 포함되어 평균 가격 수준이 상대적으로 높게 나타납니다.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


main()
