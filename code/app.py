import streamlit as st
import pandas as pd
from db_connection import get_connection

st.set_page_config(
    page_title="Olist Analytics",
    layout="wide"
)

st.title("Olist E-Commerce Dashboard")


@st.cache_data(ttl=600)
def load_data(query):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)

            return pd.DataFrame(
                cursor.fetchall(),
                columns=[col[0] for col in cursor.description]
            )


df = load_data("""
    SELECT *
    FROM workspace.gold.fact_orders
    LIMIT 100
""")

st.success("Databricks 연결 성공!")

st.subheader("주문 데이터 미리보기")
st.dataframe(df, use_container_width=True)