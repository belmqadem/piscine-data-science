import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("POSTGRES_HOST", "localhost"),
    "database": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD")
}

TABLES = ["data_2022_dec", "data_2022_nov", "data_2022_oct", "data_2023_jan"]


DATA_PATH = "/data/customer/"


def create_tables():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    for table in TABLES:
        print(f"Creating table: {table}")
        create_table_query = f'''
        CREATE TABLE IF NOT EXISTS {table} (
            event_time TIMESTAMP,
            event_type VARCHAR(50),
            product_id INT,
            price DECIMAL(10, 2),
            user_id BIGINT,
            user_session UUID
        );
        '''
        cursor.execute(create_table_query)

    for table in TABLES:
        print(f"Copying data to {table} table")
        copy_query = f'''
        COPY {table}(event_time, event_type, product_id, price, user_id, user_session) FROM '{DATA_PATH}{table}.csv' DELIMITER ',' CSV HEADER;
        '''
        cursor.execute(copy_query)

    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    create_tables()