def total_sales(rows: list[dict]) -> float:
    total = 0.0
    for row in rows:
        total += row['Global_Sales']
    return round(total, 2)

def average_sales(rows: list[dict]) -> float:
    if len(rows) == 0:
        return 0.0
    return round(total_sales(rows) / len(rows), 2)

def sales_by_genre(rows: list[dict]) -> dict:
    sales = {}
    for row in rows:
        genre = row['Genre']
        sales[genre] = sales.get(genre, 0) + row['Global_Sales']
    return sales

def best_genre(rows: list[dict]) -> str:
    sales = sales_by_genre(rows)
    return max(sales, key=sales.get)

def sales_by_platform(rows: list[dict]) -> dict:
    sales = {}
    for row in rows:
        platform = row['Platform']
        sales[platform] = sales.get(platform, 0) + row['Global_Sales']
    return sales

def best_platform(rows: list[dict]) -> str:
    sales = sales_by_platform(rows)
    return max(sales, key=sales.get)

def sales_by_year(rows: list[dict]) -> dict:
    sales = {}
    for row in rows:
        year = row['Year']
        if year is None:
            continue
        sales[year] = sales.get(year, 0) + row['Global_Sales']
    return sales

def best_year(rows: list[dict]) -> str:
    sales = sales_by_year(rows)
    return max(sales, key=sales.get)

def regional_sales(rows: list[dict]) -> dict:
    na = 0.0
    eu = 0.0
    for row in rows:
        na += row['NA_Sales']
        eu += row['EU_Sales']
    return {'NA': round(na, 2), 'EU': round(eu, 2)}

def average_international_sales(rows: list[dict]) -> float:
    total = 0.0
    for row in rows:
        international = row['EU_Sales'] + row['JP_Sales'] + row['Other_Sales']
        total += international
    if len(rows) == 0:
        return 0.0
    return round(total / len(rows), 2)