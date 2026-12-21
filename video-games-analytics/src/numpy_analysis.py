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