
import json
import math
# TODO решите задачу
def task() -> float:
    total = 0.0

    # Читаем JSON файл
    with open('input.json', 'r') as f:
        data = json.load(f)

    # Проходим по всем словарям в списке
    for item in data:
        # Получаем значения по ключам
        score = item.get('score', 0.0)
        weight = item.get('weight', 0.0)

        # Умножаем и добавляем к общей сумме
        total += score * weight

    # Округляем до 3 знаков после запятой
    return round(total, 3)
print(task())
