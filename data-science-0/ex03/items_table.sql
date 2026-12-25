CREATE TABLE item (
    product_id INT,
    category_id BIGINT,
    category_code VARCHAR(50),
    brand VARCHAR(50)
);

COPY item(product_id, category_id, category_code, brand) FROM '/data/item/item.csv' DELIMITER ',' CSV HEADER;