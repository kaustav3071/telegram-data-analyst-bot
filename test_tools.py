from tools import *

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"

file = download_file(url)

print(file)

df = load_dataset(file)

print(df.head())