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
    names = lines[0].split(',') + ['years']
    records = []
 
    for i in range(len(names)):
        names[i] = names[i].strip()
 
    for line in lines[1:]:
        values = line.split(',')
        record = {}
 
        for i in range(len(names)):
            if i == 0: # id фильма
                record[names[0]] = values[0].strip()
            if i == 1: # название
                record[names[i]] = (values[i].rsplit(' ', 1))[0].strip()
            if i == 2: # жанр
                record[names[i]] = (values[i].strip().split('|'))[0]
            if i == 3: # год
                year = (values[1].rsplit(' ', 1))[1].rstrip(')').lstrip('(')
                record[names[i]] = year
 
        records.append(record)
 
    return records

# text = '93,Vampire in Brooklyn (1995),Comedy|Horror|Romance\n94,Beautiful Girls (1996),Comedy|Drama|Romance'
# print(csv_to_records(text))