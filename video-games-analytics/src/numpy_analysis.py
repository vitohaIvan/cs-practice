import numpy as np

def analyze_sales(rows: list[dict]):
    sales = []
    for row in rows:
        sales.append(row['Global_Sales'])
    values = np.array(sales)

    print('Форма массива:', values.shape)
    print('Средние продажи:', round(values.mean(), 2))
    print('Максимальные продажи:', values.max())

    above_average = values[values > values.mean()]

    print('Записей с продажами выше среднего:', len(above_average))

def analyze_regions(rows: list[dict]):
    data = []

    for row in rows:
        data.append([row['NA_Sales'], row['EU_Sales']])

    table = np.array(data)

    print('Форма таблицы:', table.shape)
    print('Первые три строки:')
    print(table[:3, :2])