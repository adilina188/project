def read_csv(filepath: str, limit: int) -> str:
    lines = []
    with open (filepath, mode='r', encoding='utf-8') as file:
        for _ in range(limit + 1):
            line = file.readline()
            if not line:
                break
            lines.append(line)
    return ''.join(lines)

def csv_to_records(text : str) -> list[dict]:
    """
    функция разбивает csv файл на список словарей,
    с чем становится удобнее работать
    """ 
    if text.strip() == '':
        return []
 
    lines = text.strip().split('\n')
    names = lines[0].split(';')
    records = []
 
    for i in range(len(names)):
        names[i] = names[i].strip()
 
    for line in lines[1:]:
        values = line.split(';')
        record = {}
 
        for i in range(len(names)):
            record[names[i]] = values[i].strip()
            if i == 3:
                record[names[i]] = float(values[i].strip())
            if 4 <= i <= 5:
                record[names[i]] = float(values[i].replace(',', '.'))

        records.append(record)
 
    return records

text = 'Артист;Жанр;Месяц;Прослушивания;Доход (руб.);Средний рейтинг\nГром;Рок;Январь;533775;77266,30;3,4\nГром;Рок;Февраль;573907;77965,93;3,9'
print(csv_to_records(text))