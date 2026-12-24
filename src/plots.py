import matplotlib.pyplot as plt
from load_data import csv_to_records, read_csv

data = csv_to_records(read_csv('data/music_streaming.csv', 150))

fig, axes = plt.subplots(2, 2, figsize=(12, 6))

# График 1. Линейный, значения по месяцам
month_total = {}
for row in data:
    m = row["Месяц"]
    month_total[m] = month_total.get(m, 0) + float(row["Прослушивания"])

axes[0, 0].plot(list(month_total.keys()), list( month_total.values()), color="red")
axes[0, 0].set_title("Прослушивания по месяцам")
axes[0, 0].set_xlabel("Месяц")
axes[0, 0].set_ylabel("Прослушивания")

# График 2. столбчатый, доход по жанрам
genres_total = {}
for row in data:
    g = row["Жанр"]
    genres_total[g] = genres_total.get(g, 0) + float(row["Доход (руб.)"])

axes[0, 1].bar(list(genres_total.keys()), list(genres_total.values()), color="pink")
axes[0, 1].set_title("Доход по жанрам")
axes[0, 1].set_xlabel("Жанр")
axes[0, 1].set_ylabel("Доход, руб.")
axes[0, 1].set_ylim(bottom=0)
axes[0, 1].tick_params(axis="x", rotation=35) # повернуть надписи на оси х чтобы не слипались

# График 3. Гистограмма - колво записей и средний рейтинг
rating = [float(row["Средний рейтинг"]) for row in data]
counts = len(data)

axes[1, 0].hist(rating, bins=10, color="yellow", edgecolor="orange")
axes[1, 0].set_title("Распределения среднего рейтинга")
axes[1, 0].set_xlabel("Средний рейтинг")
axes[1, 0].set_ylabel("Количество записей")

# График 4. Точечный - зависимость среднего рейтинга от прсолушивания
listens = [float(row["Прослушивания"]) for row in data]
ratings_for_scatter = [float(row["Средний рейтинг"]) for row in data]

axes[1, 1].scatter(listens, ratings_for_scatter, s=70, alpha=0.8, color='coral')
axes[1, 1].set_title("Зависимость среднего рейтинга от прослушивания")
axes[1, 1].set_xlabel("Прослушивания")
axes[1, 1].set_ylabel("Средний рейтинг")

fig.suptitle("Данные по музыкальным стримингам")
fig.tight_layout(rect=[0, 0, 1, 0.95])

plt.tight_layout()
# plt.show()

plt.savefig("charts/by_category.png")