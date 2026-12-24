from load_data import csv_to_records, read_csv
import numpy as np

# сумма строк
def count_rows(data: list[dict]) -> int:
    return len(data)

# среднее по столбцу и строке
def average(data: list[dict], column: str):
    count, total = 0, 0
    for row in data:
        total += float(row[column])
        count += 1
    return round(total / count, 1)

# топовая категория
def find_top_category(data: list[dict], cat_column: str, val_column: str):
    totals = {}
    for row in data:
        if cat_column not in row or val_column not in row:
            continue
        value = row[val_column]
        category = row[cat_column]
        totals[category] = totals.get(category, 0) + float(value)
    top_category = max(totals, key=totals.get)
    return top_category

# общие значения по месяцам
def group_month(data, month_column, val_column):
    totals = {}
    for row in data:
        value = row[val_column]
        month = row[month_column]
        totals[month] = totals.get(month, 0) + float(value)
    result = max(totals, key=totals.get)
    return result

# сравнение групп(жанров и тд)
def compare_groups(data, genre_1, genre_2, val_column):
    total_1 = 0
    total_2 = 0
    for row in data:
        value = row[val_column]
        if row["Жанр"] == genre_1:
            total_1 += value
        if row["Жанр"] == genre_2:
            total_2 += value
    if total_1 > total_2:
        return total_1 - total_2
    elif total_1 < total_2:
        return total_2 - total_1
    else:
        return 0

# самый высокий рейтинг
def high_rating_percent(data):
    good_rows = 0
    for row in data:
        rating = row["Средний рейтинг"]
        if rating >= 4.0:
            good_rows += 1
    return round((good_rows / len(data)) * 100, 1)

def main():
    data = csv_to_records(read_csv('data/music_streaming.csv', 150))

    values = np.array([
        [float(row["Прослушивания"])] for row in data
    ])

    print(f'Сколько элементов в массиве: {values.shape}')
    print(f'Среднее: {values.mean()}, максимум: {values.max()}')
    above_average = values[values > values.mean()]
    print(f'Сколько значений выше среднего: {len(above_average)}')

    table = np.array([
        [float(row["Прослушивания"]), float(row["Доход (руб.)"])] for row in data
    ])
    print(f'Сколько элементов в массиве: {table.shape}')
    print(table[:3, :2])

    rows_counts = count_rows(data)
    average_income = average(data, "Доход (руб.)")
    top_category = find_top_category(data, "Артист", "Средний рейтинг")
    month = group_month(data, "Месяц", "Прослушивания")
    compare_genres = compare_groups(data, "Поп", "Электроника", "Прослушивания")
    high_rating = high_rating_percent(data)

    report_lines = [
        f'1. Сколько всего прочитано строк: {rows_counts}',
        f'2. Средний доход: {average_income}',
        f'3. Артист с самым высоким рейтингом: {top_category}',
        f'4. Самый прослушиваемый месяц: {month}',
        f'5. Разница прослушиваний жанров Поп и Электроника: {compare_genres}',
        f'6. Артисты, имеющие рейтинг выше 4.0(в процентах): {high_rating} %'
    ]

    report_text = '\n'.join(report_lines)

    print(report_text)

    with open('results/answers.txt', mode="w", encoding='utf-8') as out_file:
        out_file.write(report_text)

if __name__ == "__main__":
    main()