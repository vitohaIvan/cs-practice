def total_sales(rows: list[dict]) -> float:
    total = 0.0

    for row in rows:
        total += row['Global_Sales']

    return round(total, 2)
