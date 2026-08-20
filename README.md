# CABLE Fashion AI Project

패션 이커머스 실무형 데이터 프로젝트입니다.

## 프로젝트 목적
1. 매출/이익/ROAS를 분석한다.
2. 가격·할인·광고·방문 데이터를 이용해 판매량을 예측한다.
3. 고객 행동 데이터로 구매 가능성을 예측한다.
4. K-Means로 고객을 세분화해 마케팅 전략을 제안한다.
5. Streamlit 대시보드로 결과를 업무 화면처럼 제공한다.

## 폴더 구조
- `app.py` : Streamlit 대시보드
- `run_analysis.py` : 콘솔 분석 실행
- `data/products.csv` : 상품 마스터
- `data/daily_sales.csv` : 일별 상품 매출
- `data/customers.csv` : 고객 행동 데이터
- `sql/schema.sql` : PostgreSQL/Supabase용 테이블 구조
- `requirements.txt` : 필요한 Python 패키지

## 실행 방법

### 1. 가상환경
```bash
python -m venv venv
source venv/bin/activate
```

Windows:
```bash
venv\Scripts\activate
```

### 2. 패키지 설치
```bash
pip install -r requirements.txt
```

### 3. 분석 코드 실행
```bash
python run_analysis.py
```

### 4. Streamlit 대시보드 실행
```bash
streamlit run app.py
```

브라우저에서 자동으로 대시보드가 열립니다.

## 실제 회사에서의 활용
- MD: 상품별 매출, 이익, 판매량 분석
- 마케팅: ROAS, 구매 가능성 높은 고객 타겟팅
- 재고/생산: 판매량 예측 기반 발주 의사결정
- CRM: 고객 군집별 쿠폰/멤버십/재방문 캠페인
- 경영관리: 월별 매출 및 매출총이익 대시보드

## 포트폴리오 설명 예시
“패션 이커머스의 매출·광고·고객 행동 데이터를 분석하고, 판매량 예측과 구매전환 예측 모델을 구축했습니다. 또한 K-Means 고객 세분화를 통해 CRM 전략을 제안하고 Streamlit 대시보드로 시각화했습니다.”