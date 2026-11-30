INSERT INTO supplier(name,inn,rating) VALUES
 ('ООО «Альфа-Снаб»','7701000001',4.6),('ООО «Бета-Трейд»','7702000002',4.1),('ООО «Гамма-Опт»','7703000003',3.7);
INSERT INTO customer(name,inn,credit_limit) VALUES
 ('ИП Иванов А.А.','500100000001',150000),('ООО «Магазин-1»','7704000004',400000);
INSERT INTO product(sku,title,unit,retail_price) VALUES
 ('SKU-001','Мука пшеничная в/с, 50 кг','меш',2100),('SKU-002','Сахар-песок, 50 кг','меш',3600),('SKU-003','Масло подсолнечное, 5 л','шт',640);
INSERT INTO warehouse(name,address) VALUES ('Склад №1','г. Москва, учебный адрес');
INSERT INTO purchase_order(supplier_id,po_date,status) VALUES (1,'2026-10-05','принят'),(2,'2026-10-07','принят');
INSERT INTO purchase_item VALUES (1,1,200,1850),(1,2,100,3200),(2,3,500,540);
INSERT INTO stock VALUES (1,1,200),(1,2,100),(1,3,500);
INSERT INTO sales_order(customer_id,so_date,status) VALUES (1,'2026-10-10','отгружен'),(2,'2026-10-12','отгружен');
INSERT INTO sales_item VALUES (1,1,20,2050),(1,3,50,610),(2,1,60,2000),(2,2,40,3500);
