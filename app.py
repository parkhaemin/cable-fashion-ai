
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import (
    mean_absolute_error, mean_squared_error, r2_score,
    accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
)

st.set_page_config(page_title="CABLE Fashion AI Dashboard", layout="wide")

BASE = Path(__file__).parent
DATA = BASE / "data"

@st.cache_data
def load_data():
    sales = pd.read_csv(DATA / "daily_sales.csv", parse_dates=["date"])
    customers = pd.read_csv(DATA / "customers.csv")
    products = pd.read_csv(DATA / "products.csv")
    return sales, customers, products

sales, customers, products = load_data()

st.title("CABLE Fashion AI Dashboard")
st.caption("패션 이커머스 매출 분석 · 판매량 예측 · 구매 예측 · 고객 세분화")

page = st.sidebar.radio(
    "메뉴",
    ["1. 경영 대시보드", "2. 상품/매출 분석", "3. 판매량 예측", "4. 구매고객 예측", "5. 고객 세분화"]
)

if page == "1. 경영 대시보드":
    latest = sales["date"].max()
    recent = sales[sales["date"] >= latest - pd.Timedelta(days=29)]
    prev = sales[(sales["date"] >= latest - pd.Timedelta(days=59)) &
                 (sales["date"] < latest - pd.Timedelta(days=29))]

    revenue = recent["revenue"].sum()
    margin = recent["gross_margin"].sum()
    qty = recent["quantity"].sum()
    prev_rev = max(prev["revenue"].sum(), 1)
    growth = (revenue/prev_rev - 1)*100

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("최근 30일 매출", f"{revenue:,.0f}원", f"{growth:.1f}%")
    c2.metric("최근 30일 판매수량", f"{qty:,}개")
    c3.metric("최근 30일 매출총이익", f"{margin:,.0f}원")
    c4.metric("최근 30일 ROAS", f"{revenue/max(recent['ad_spend'].sum(),1):.2f}")

    monthly = sales.assign(month=sales["date"].dt.to_period("M").astype(str)).groupby("month")["revenue"].sum()
    st.subheader("월별 매출 추이")
    st.line_chart(monthly)

    top = recent.groupby("product_name")[["revenue","quantity","gross_margin"]].sum().sort_values("revenue",ascending=False)
    st.subheader("최근 30일 상위 상품")
    st.dataframe(top, use_container_width=True)

elif page == "2. 상품/매출 분석":
    st.header("상품 및 매출 분석")
    category = st.selectbox("카테고리", ["ALL"] + sorted(sales["category"].unique().tolist()))
    df = sales if category=="ALL" else sales[sales["category"]==category]

    by_product = df.groupby("product_name")[["revenue","quantity","gross_margin","ad_spend"]].sum()
    by_product["ROAS"] = by_product["revenue"] / by_product["ad_spend"].replace(0,np.nan)
    by_product = by_product.sort_values("revenue", ascending=False)

    st.dataframe(by_product, use_container_width=True)
    st.bar_chart(by_product["revenue"])

    st.subheader("비즈니스 해석")
    if len(by_product):
        best = by_product.index[0]
        st.write(f"- 매출 1위 상품: **{best}**")
        st.write("- 매출뿐 아니라 gross_margin과 ROAS를 함께 봐야 실제 효율이 좋은 상품을 찾을 수 있습니다.")
        st.write("- 판매량이 높아도 할인율·원가가 높으면 이익이 낮을 수 있습니다.")

elif page == "3. 판매량 예측":
    st.header("Linear Regression 판매량 예측")
    ml = sales.copy()
    X = ml[["selling_price","discount_rate","ad_spend","visits","views"]]
    y = ml["quantity"]
    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=.2,random_state=42)

    model = LinearRegression()
    model.fit(X_train,y_train)
    pred = model.predict(X_test)

    mae = mean_absolute_error(y_test,pred)
    rmse = np.sqrt(mean_squared_error(y_test,pred))
    r2 = r2_score(y_test,pred)

    c1,c2,c3=st.columns(3)
    c1.metric("MAE", f"{mae:.2f}")
    c2.metric("RMSE", f"{rmse:.2f}")
    c3.metric("R²", f"{r2:.3f}")

    st.subheader("신규 조건 입력")
    c1,c2,c3 = st.columns(3)
    price = c1.number_input("판매가격", 10000, 200000, 59000, step=1000)
    discount = c2.slider("할인율",0,40,10)
    ad = c3.number_input("광고비",0,1000000,150000,step=10000)
    c4,c5 = st.columns(2)
    visits = c4.number_input("예상 방문수",1,500,120)
    views = c5.number_input("예상 조회수",1,1000,200)

    new = pd.DataFrame([[price,discount,ad,visits,views]], columns=X.columns)
    result = max(0, model.predict(new)[0])
    st.success(f"예상 판매량: 약 {result:.1f}개")

elif page == "4. 구매고객 예측":
    st.header("고객 구매 가능성 예측")
    features=["age","visit_count_30d","view_count_30d","cart_count_30d","wishlist_count","days_since_last_visit"]
    X=customers[features]
    y=customers["purchased_30d"]
    X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)

    lr=LogisticRegression(max_iter=2000)
    rf=RandomForestClassifier(n_estimators=200,random_state=42,class_weight="balanced")
    lr.fit(X_train,y_train)
    rf.fit(X_train,y_train)

    rows=[]
    for name,model in [("Logistic Regression",lr),("Random Forest",rf)]:
        pred=model.predict(X_test)
        rows.append([
            name,
            accuracy_score(y_test,pred),
            precision_score(y_test,pred,zero_division=0),
            recall_score(y_test,pred,zero_division=0),
            f1_score(y_test,pred,zero_division=0)
        ])
    result=pd.DataFrame(rows,columns=["Model","Accuracy","Precision","Recall","F1"]).set_index("Model")
    st.dataframe(result.style.format("{:.3f}"), use_container_width=True)

    imp=pd.Series(rf.feature_importances_,index=features).sort_values(ascending=False)
    st.subheader("Random Forest Feature Importance")
    st.bar_chart(imp)

    st.subheader("신규 고객 구매확률")
    vals={}
    cols=st.columns(3)
    vals["age"]=cols[0].number_input("나이",19,80,35)
    vals["visit_count_30d"]=cols[1].number_input("30일 방문수",0,100,12)
    vals["view_count_30d"]=cols[2].number_input("30일 조회수",0,300,30)
    cols=st.columns(3)
    vals["cart_count_30d"]=cols[0].number_input("장바구니수",0,50,3)
    vals["wishlist_count"]=cols[1].number_input("찜 수",0,50,4)
    vals["days_since_last_visit"]=cols[2].number_input("최근 방문 후 경과일",0,365,5)
    new=pd.DataFrame([[vals[f] for f in features]],columns=features)
    prob=rf.predict_proba(new)[0,1]
    st.success(f"예상 구매확률: {prob*100:.1f}%")

elif page == "5. 고객 세분화":
    st.header("K-Means 고객 세분화")
    features=["visit_count_30d","view_count_30d","cart_count_30d","purchase_amount_12m","orders_12m"]
    X=customers[features]
    scaler=StandardScaler()
    Xs=scaler.fit_transform(X)

    k=st.slider("군집 수 K",2,6,4)
    km=KMeans(n_clusters=k,random_state=42,n_init=10)
    temp=customers.copy()
    temp["cluster"]=km.fit_predict(Xs)

    profile=temp.groupby("cluster")[features].mean().round(1)
    st.dataframe(profile,use_container_width=True)

    st.subheader("군집별 고객 수")
    st.bar_chart(temp["cluster"].value_counts().sort_index())

    st.subheader("마케팅 활용 예시")
    st.write("- 구매금액·주문수가 높은 군집 → VIP/충성 고객: 신상품 선공개, 멤버십")
    st.write("- 방문·조회는 높지만 구매가 낮은 군집 → 잠재 고객: 쿠폰/리타겟팅")
    st.write("- 최근 활동이 낮은 군집 → 이탈 위험: 재방문 캠페인")
