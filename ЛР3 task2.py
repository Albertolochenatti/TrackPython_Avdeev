# TODO Напишите функцию find_common_participants
def find_common_participants(participants1, participants2, separator=","):
    group1 = participants1.split(separator)
    group2 = participants2.split(separator)
    common_participants = list(set(group1) & set(group2))
    common_participants.sort()
    return common_participants

participants1 = "Иванов,Петров,Сидоров"
participants2 = "Петров,Сидоров,Смирнов"
result = find_common_participants(participants1, participants2)
print(f"Общие участники (запятая как разделитель): {result}")

# TODO Провеьте работу функции с разделителем отличным от запятой
participants_1x = "Иванов|Петров|Сидоров"
participants_2x = "Петров|Сидоров|Смирнов"
result_x = find_common_participants(participants_1x, participants_2x, separator="|")
print(f"Общие участники (вертикальная черта как разделитель): {result_x}")