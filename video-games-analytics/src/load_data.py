import csv

def load_data(path: str) -> list[dict]:
    rows = []
    with open(path, encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            row['Rank'] = int(row['Rank'])

            if row['Year'] == 'N/A' or row['Year'] == '':
                row['Year'] = None
            else:
                row['Year'] = int(row['Year'])

            row['NA_Sales'] = float(row['NA_Sales'])
            row['EU_Sales'] = float(row['EU_Sales'])
            row['JP_Sales'] = float(row['JP_Sales'])
            row['Other_Sales'] = float(row['Other_Sales'])
            row['Global_Sales'] = float(row['Global_Sales'])

            rows.append(row)
    return rows

