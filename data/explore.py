import pandas as pd
import sys

year = int(sys.argv[1])
df = pd.read_csv(f'data_{year}.csv')


category = 'pfr_player_name'
boorda = df[['votes', category]]

result = df.groupby('pick').sum().sort_values(by='votes', ascending=False)
print(result.head(10))
