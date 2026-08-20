CREATE TABLE products (
  product_id VARCHAR(20) PRIMARY KEY,
  product_name VARCHAR(100),
  category VARCHAR(30),
  list_price INTEGER,
  unit_cost INTEGER
);

CREATE TABLE daily_sales (
  date DATE,
  product_id VARCHAR(20),
  product_name VARCHAR(100),
  category VARCHAR(30),
  list_price INTEGER,
  discount_rate INTEGER,
  selling_price INTEGER,
  ad_spend INTEGER,
  visits INTEGER,
  views INTEGER,
  quantity INTEGER,
  revenue BIGINT,
  cost BIGINT,
  gross_margin BIGINT
);

CREATE TABLE customers (
  customer_id VARCHAR(20) PRIMARY KEY,
  age INTEGER,
  gender VARCHAR(10),
  region VARCHAR(30),
  visit_count_30d INTEGER,
  view_count_30d INTEGER,
  cart_count_30d INTEGER,
  wishlist_count INTEGER,
  days_since_last_visit INTEGER,
  purchased_30d INTEGER,
  purchase_amount_30d BIGINT,
  orders_12m INTEGER,
  purchase_amount_12m BIGINT
);