from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# queries are all column names in the draft data
queries = ['college', 'pfr_player_name', 'position', 'team', 'side']
data_years = [str(y) for y in range(2000, 2025) ]

def rank(df, category):
    borda = df[['votes', category]]

    # special case needed to handle player name collisions as in 2023 draft
    if category == 'pfr_player_name':
        result = borda.groupby('votes').sum().sort_values(by='votes',ascending=False)
    else:
        result = borda.groupby(category).sum().sort_values(by='votes',ascending=False)

    if category == 'college' or category == 'pfr_player_name':  #for brevity return only the top 20
        return result.head(20)
    else:
        return result

@app.route('/', methods=['GET', 'POST'])
def run_query():
    result = ''
    year = None
    query = None
    message = None
    if request.method == 'POST':
        query = request.form.get('query')
        year = request.form.get('year')
        if query in queries and year in data_years:
            data = f'data/data_{year}.csv'
            df = pd.read_csv(data)
            result = rank(df, query)
        else:
            if query not in queries:
                result = 'No query selected'
            if year not in data_years:
                result = 'No year selected'
    if query != None or year != None:
        message = f'Query: {query}, Year: {year}'
    else:
        message = ''
    return render_template('index.html', result=result, year=year, query=query, message=message)

if __name__ == '__main__':
    app.run(debug=True)