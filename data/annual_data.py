import nfl_data_py as nfl
import pandas as pd
import sys

def get_annual_data(year):
    years = range(year, year+1)  
    draft_data = nfl.import_draft_picks(years)
    df = pd.DataFrame(draft_data) # convert to dataframe

    # get rid of unwanted columns, introduce votes column.
    df2 = df[['pick', 'team', 'pfr_player_name', 'position', 'college', 'side']].copy()
    df2['votes'] = len(df2) + 1 - df2['pick']

    # Save dataset to a CSV
    df2.to_csv(f'data_{year}.csv', index=False)


year = int(sys.argv[1])
get_annual_data(year)