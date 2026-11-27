from extract import extract_dollar
from transform import transform_data
from load import data_load
raw_data = extract_dollar()
df = transform_data(raw_data)
data_load(df)