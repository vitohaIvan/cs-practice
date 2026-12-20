from src.load_data import load_data
from src.analysis import total_sales

rows = load_data('data/source.csv')

print('Количество записей:', len(rows))
print('Мировые продажи, млн копий:', total_sales(rows))