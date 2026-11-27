import pandas as pd
from extract import extract_dollar
def transform_data(raw_data):
    df = pd.DataFrame(raw_data)
    df['data'] = pd.to_datetime(df['data'], dayfirst=True)
    df['valor'] = df['valor'].astype(float)
    df['variacao_pct'] = df['valor'].pct_change()*100
    return df
