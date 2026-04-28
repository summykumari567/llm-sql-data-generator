import json
from openai import OpenAI

client = OpenAI()

def generate_synthetic_data(conn, table: str, schema: str, n_rows: int = 100):
    prompt = f"""
    Generate {n_rows} realistic INSERT row data for table {table}.
    Schema:
    {schema}

    Return JSON:
    {{
      "rows": [{{column:value}}]
    }}
    """

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )

    rows = json.loads(response.choices[0].message.content)["rows"]

    with conn.cursor() as cur:
        for row in rows:
            cols = ",".join(row.keys())
            vals = ",".join(["%s"] * len(row))
            cur.execute(
                f"INSERT INTO {table} ({cols}) VALUES ({vals})",
                list(row.values())
            )

    conn.commit()