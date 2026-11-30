-- Логическая модель оптовой торговли (ОКВЭД 46.90), учебная БД wholesale_db
CREATE TABLE supplier (
  supplier_id   SERIAL PRIMARY KEY,
  name          VARCHAR(120) NOT NULL,
  inn           CHAR(10) UNIQUE NOT NULL,
  rating        NUMERIC(3,2) CHECK (rating BETWEEN 0 AND 5),
  is_active     BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE TABLE customer (
  customer_id   SERIAL PRIMARY KEY,
  name          VARCHAR(120) NOT NULL,
  inn           VARCHAR(12) UNIQUE NOT NULL,
  credit_limit  NUMERIC(12,2) NOT NULL DEFAULT 0
);
CREATE TABLE product (
  product_id    SERIAL PRIMARY KEY,
  sku           VARCHAR(30) UNIQUE NOT NULL,
  title         VARCHAR(150) NOT NULL,
  unit          VARCHAR(10) NOT NULL DEFAULT 'шт',
  retail_price  NUMERIC(12,2) NOT NULL CHECK (retail_price >= 0)
);
CREATE TABLE warehouse (
  warehouse_id  SERIAL PRIMARY KEY,
  name          VARCHAR(80) NOT NULL,
  address       VARCHAR(200)
);
CREATE TABLE purchase_order (
  po_id         SERIAL PRIMARY KEY,
  supplier_id   INT NOT NULL REFERENCES supplier(supplier_id),
  po_date       DATE NOT NULL,
  status        VARCHAR(20) NOT NULL DEFAULT 'создан'
);
CREATE TABLE purchase_item (
  po_id         INT REFERENCES purchase_order(po_id),
  product_id    INT REFERENCES product(product_id),
  qty           INT NOT NULL CHECK (qty > 0),
  unit_cost     NUMERIC(12,2) NOT NULL,
  PRIMARY KEY (po_id, product_id)
);
CREATE TABLE stock (
  warehouse_id  INT REFERENCES warehouse(warehouse_id),
  product_id    INT REFERENCES product(product_id),
  qty_on_hand   INT NOT NULL DEFAULT 0 CHECK (qty_on_hand >= 0),
  PRIMARY KEY (warehouse_id, product_id)
);
CREATE TABLE sales_order (
  so_id         SERIAL PRIMARY KEY,
  customer_id   INT NOT NULL REFERENCES customer(customer_id),
  so_date       DATE NOT NULL,
  status        VARCHAR(20) NOT NULL DEFAULT 'создан'
);
CREATE TABLE sales_item (
  so_id         INT REFERENCES sales_order(so_id),
  product_id    INT REFERENCES product(product_id),
  qty           INT NOT NULL CHECK (qty > 0),
  unit_price    NUMERIC(12,2) NOT NULL,
  PRIMARY KEY (so_id, product_id)
);
-- журнал рекомендаций по выбору поставщика (прозрачность решений)
CREATE TABLE supplier_recommendation (
  rec_id        SERIAL PRIMARY KEY,
  product_id    INT NOT NULL REFERENCES product(product_id),
  supplier_id   INT NOT NULL REFERENCES supplier(supplier_id),
  score         NUMERIC(5,2) NOT NULL,
  explanation   TEXT NOT NULL,
  decided_by    VARCHAR(60),
  created_at    TIMESTAMP NOT NULL DEFAULT now()
);
