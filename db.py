import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="your_db",
        user="postgres",
        password="password"
    )

def get_table_schema(conn, table_name):
    query = f"""
    SELECT column_name, data_type
    FROM information_schema.columns
    WHERE table_name = '{table_name}';
    """
    with conn.cursor() as cur:
        cur.execute(query)
        columns = cur.fetchall()

    return "\n".join([f"{col[0]}: {col[1]}" for col in columns])