from src.load_data import load_data
from src.analysis import total_sales, average_sales
from src.analysis import sales_by_genre, best_genre

rows = load_data('data/source.csv')

print('Количество записей:', len(rows))
print('Мировые продажи, млн копий:', total_sales(rows))
print('Средние продажи, млн копий:', average_sales(rows))
print('Продажи по жанрам:', sales_by_genre(rows))
print('Самый продаваемый жанр:', best_genre(rows))