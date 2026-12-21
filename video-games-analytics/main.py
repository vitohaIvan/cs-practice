from src.load_data import load_data
from src.analysis import (
    total_sales,
    average_sales,
    best_genre,
    best_platform,
    sales_by_year,
    best_year,
    regional_sales,
    average_international_sales
)
from src.numpy_analysis import analyze_sales, analyze_regions

def main():
    rows = load_data('data/source.csv')

    regions = regional_sales(rows)
    years = sales_by_year(rows)

    result = f'Количество записей: {len(rows)}\n'
    result += f'Общие продажи: {total_sales(rows)} млн копий\n'
    result += f'Средние продажи: {average_sales(rows)} млн копий\n'
    result += f'Лидирующий жанр: {best_genre(rows)}\n'
    result += f'Лидирующая платформа: {best_platform(rows)}\n'
    result += f'Лидирующий год выпуска: {best_year(rows)}\n'
    result += f'Продажи в Северной Америке: {regions["NA"]} млн копий\n'
    result += f'Продажи в Европе: {regions["EU"]} млн копий\n'
    result += f'Средние международные продажи: {average_international_sales(rows)} млн копий\n'
    result += '\nПродажи по годам выпуска:\n'

    for year in sorted(years):
        result += f'{year}: {round(years[year], 2)} млн копий\n'
    print(result)

    with open('results/answers.txt', 'w', encoding='utf-8') as file:
        file.write(result)

    analyze_sales(rows)
    analyze_regions(rows)

if __name__ == '__main__':
    main()