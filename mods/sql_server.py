import pyodbc
import pandas as pd

def connect_sql_server(conn_str: str):
    return pyodbc.connect(conn_str)

def run_query(conn, query: str):
    return pd.read_sql(query, conn)
