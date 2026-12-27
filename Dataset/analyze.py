#for analyzing thoose xlsx file 
#this file is important
from pathlib import Path
import pandas as pd

file = Path(__file__).parent / "11.tourist-arrival-by-purpose-of-visit-19932024.csv.xlsx"
df = pd.read_excel(file)

print(df.head(10))
print(df.columns.tolist())
df.info()