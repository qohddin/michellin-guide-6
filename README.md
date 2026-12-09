# MICHELIN GUIDE BUSAN · 맛집 지도 & 데이터 분석 (Luxury Editorial Edition)

## 주요 기능 및 디자인 특징

1. **럭셔리 에디토리얼 웹 디자인 (`.streamlit/config.toml` & 커스텀 CSS)**:
   - 미쉐린 가이드 시그니처 컬러(옵시디언 블랙, 미쉐린 크림슨 `#B81D24`, 샴페인 골드 `#C5A059`, 웜 아이보리 `#FAF8F5`)와 세리프·산세리프 타이포그래피(`Cormorant Garamond` + `Pretendard`) 적용
   - 다크 옵시디언 사이드바 네비게이션 및 에디토리얼 KPI 카드, 인사이트 콜아웃 적용
2. **부산 미쉐린 식당 위치 & 별점 상세 지도 (`pages/1_michelin_map.py`)**:
   - 행정구·미쉐린 등급·한글 가격대(1~4단계)·식당명/메뉴 검색 필터 지원
   - 지도 핀에 마우스 커서를 올리거나 클릭 시 **별점 배지, 가격 단계, 음식 분류, 도로명 주소**가 담긴 상세 정보 카드 표시
3. **음식 분류별 원그래프 & 수치 분석 (`pages/2_michelin_category.py`)**:
   - 도넛 원그래프, 등급별 누적 막대그래프, 상위 10개 세부 음식 종류 차트 및 진행률 바(`ProgressColumn`) 통합 수치 표 제공
   - 조건 내 **오늘의 미슐랭 맛집 랜덤 추천 카드** 기능 포함

## 실행 방법

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
