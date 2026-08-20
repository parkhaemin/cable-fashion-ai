
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, classification_report

BASE = Path(__file__).parent
sales = pd.read_csv(BASE/"data/daily_sales.csv", parse_dates=["date"])
customers = pd.read_csv(BASE/"data/customers.csv")

print("=== 1. 매출 분석 ===")
print("총매출:", f"{sales['revenue'].sum():,.0f}")
print(sales.groupby("product_name")["revenue"].sum().sort_values(ascending=False).head())

print("\n=== 2. 판매량 예측 ===")
X=sales[["selling_price","discount_rate","ad_spend","visits","views"]]
y=sales["quantity"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42)
model=LinearRegression().fit(X_train,y_train)
pred=model.predict(X_test)
print("MAE:", mean_absolute_error(y_test,pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test,pred)))
print("R2:", r2_score(y_test,pred))

print("\n=== 3. 구매 예측 ===")
features=["age","visit_count_30d","view_count_30d","cart_count_30d","wishlist_count","days_since_last_visit"]
X=customers[features]
y=customers["purchased_30d"]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
rf=RandomForestClassifier(n_estimators=200,random_state=42,class_weight="balanced").fit(X_train,y_train)
pred=rf.predict(X_test)
print(classification_report(y_test,pred))
