import sqlite3
def data_load(df):
    conn = sqlite3.connect("data/finance.db")
    df.to_sql("dolar_historico", conn, if_exists="replace", index=False)
    conn.close()
    print("Dados carregados no banco")