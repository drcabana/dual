from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Queries are all column names in the draft data.
queries = ['college', 'pfr_player_name', 'position', 'team', 'side']
data_years = [str(y) for y in range(1980, 2025)]

# Used in index.html to generate dropdown menu code.
query_options = [
    {'id': '',                'name': ''},
    {'id': 'college',         'name': 'Top 25 Colleges'},
    {'id': 'pfr_player_name', 'name': 'Top 25 Players'},
    {'id': 'position',        'name': 'Player Positions'},
    {'id': 'team',            'name': 'NFL Teams'},
    {'id': 'side',            'name': 'Offense/Defense/Special'},
]

def rank(df, category):
	borda = df[['votes', category]]

	# Special case is needed to handle player name collisions, as in 2023 draft.
	if category == 'pfr_player_name':
		result = borda.groupby('votes').sum().sort_values(by='votes', ascending=False)
	else:
		result = borda.groupby(category).sum().sort_values(by='votes', ascending=False)

    # For brevity
	if category == 'college' or category == 'pfr_player_name':
		return result.head(25)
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
	if query is not None or year is not None:
		message = f'Query: {query}, Year: {year}'
	else:
		message = ''
	return render_template(
		'index.html', result=result, year=year, query=query, query_options=query_options, message=message
	)


if __name__ == '__main__':
	app.run(debug=True)

