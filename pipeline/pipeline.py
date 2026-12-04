# this data pipeline will get some input and will product some output

import sys
import pandas as pd

# 1. parameterize it, and process pipeline for a specific month (12, dec)
print('arguments', sys.argv) # what ever u pass after 'python3 pipeline.py ______' will pass in the terminal
month = int(sys.argv[1]) # sys.argv[1] grabs the first argument you type after the script name in the terminal

df = pd.DataFrame({"day": [1,2],
                   "num_passengers": [3,4]})
df['month'] = month
print(df.head())

df.to_parquet(f"output_{month}.parquet") # binary format for data, optimized compared to csv

print(f'hello pipeline, month={month}')




