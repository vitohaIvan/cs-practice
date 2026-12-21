from src.load_data import load_data
from src.analysis import total_sales, average_sales
from src.analysis import sales_by_genre, best_genre
from src.analysis import sales_by_platform, best_platform
from src.analysis import sales_by_year, best_year
from src.analysis import regional_sales
from src.analysis import average_international_sales

rows = load_data('data/source.csv')
regions = regional_sales(rows)

print('Количество записей:', len(rows))
print('Мировые продажи, млн копий:', total_sales(rows))
print('Средние продажи, млн копий:', average_sales(rows))
print('Продажи по жанрам:', sales_by_genre(rows))
print('Самый продаваемый жанр:', best_genre(rows))
print('Продажи по платформам:', sales_by_platform(rows))
print('Самая продаваемая платформа:', best_platform(rows))
print('Продажи по годам выпуска:', sales_by_year(rows))
print('Лидирующий год выпуска:', best_year(rows))
print('Продажи в Северной Америке:', regions['NA'])
print('Продажи в Европе:', regions['EU'])
print('Разница:', round(regions['NA'] - regions['EU'], 2))
print('Средние продажи вне Северной Америки:',average_international_sales(rows))