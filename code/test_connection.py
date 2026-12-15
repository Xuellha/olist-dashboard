from db_connection import get_connection
import pandas as pd

with get_connection() as conn:
    with conn.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM workspace.gold.fact_orders
            LIMIT 10
        """)

        df = pd.DataFrame(
            cursor.fetchall(),
            columns=[col[0] for col in cursor.description]
        )

print(df)