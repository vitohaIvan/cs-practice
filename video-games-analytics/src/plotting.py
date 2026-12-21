import matplotlib.pyplot as plt
from pathlib import Path
from src.analysis import sales_by_year, sales_by_genre

charts = Path('charts')
charts.mkdir(exist_ok=True)

def plot_by_year(rows: list[dict]):
    sales = sales_by_year(rows)
    years = sorted(sales)
    values = [sales[year] for year in years]

    fig, ax = plt.subplots(figsize=(12,6))
    ax.plot(years, values, marker='o')

    ax.set_title('Продажи видеоигр по годам')
    ax.set_xlabel('Год выпуска')
    ax.set_ylabel('Продажи, млн копий')
    ax.grid()

    fig.savefig(charts / 'by_year.png', dpi=160)
    plt.close(fig)

def plot_by_genre(rows: list[dict]):
    sales = sales_by_genre(rows)
    genres = sorted(sales)
    values = [sales[genre] for genre in genres]

    fig, ax = plt.subplots(figsize=(14,6))
    ax.bar(genres, values)

    ax.set_title('Продажи видеоигр по жанрам')
    ax.set_xlabel('Жанр')
    ax.set_ylabel('Продажи, млн копий')
    ax.set_ylim(bottom=0)

    fig.tight_layout()
    fig.savefig(charts / 'by_genre.png', dpi=160)
    plt.close(fig)

def plot_dist(rows: list[dict]):
    values = [row['Global_Sales'] for row in rows]

    fig, ax = plt.subplots(figsize=(12,6))
    ax.hist(values, bins=100)

    ax.set_title('Распределение мировых продаж видеоигр')
    ax.set_xlabel('Продажи млн копий')
    ax.set_ylabel('Кол-во записей')
    ax.set_xlim(0,10)
    ax.grid(axis='y')

    fig.savefig(charts / 'distribution.png', dpi=160)
    plt.close(fig)

def plot_regional_scatter(rows: list[dict]):
    na = [row['NA_Sales'] for row in rows]
    eu = [row['EU_Sales'] for row in rows]

    fig, ax = plt.subplots(figsize=(12,6))
    ax.scatter(na, eu, s=15, alpha=0.5)

    ax.set_title('Связь продаж в северной америке и Европе')
    ax.set_xlabel('Северная Америка, млн копий')
    ax.set_ylabel('Европа, млн копий')
    ax.grid()

    fig.savefig(charts / 'regional_scatter.png', dpi=160)
    plt.close(fig)