from db import get_connection, get_table_schema
from generator import generate_synthetic_data

if __name__ == "__main__":
    conn = get_connection()
    table = "your_table"

    schema = get_table_schema(conn, table)

    generate_synthetic_data(conn, table, schema, n_rows=50)

    print("✅ Data generated successfully")