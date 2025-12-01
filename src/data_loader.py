import sqlite3
import pandas as pd


def load_data(path="data/phishing.db"):
    conn = sqlite3.connect(path)
    df = pd.read_sql_query("SELECT * FROM phishing_data", conn)
    conn.close()
    return df
