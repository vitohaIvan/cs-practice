from src.load_data import load_data

rows = load_data('data/source.csv')

print(len(rows))
print(rows[0])

print(type(rows[0]['Global_Sales']))
print(type(rows[0]['Year']))