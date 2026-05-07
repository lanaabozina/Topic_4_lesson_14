my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]

def print_elements(data):
    # Проверяю, не пустой ли список (базовый случай)
    if len(data) == 0:
        print("Конец списка")
    else:
        # Печатаю самый первый элемент
        print(data[0])
        
        # Отрезаю первый элемент и отдаю функции то, что осталось
        remaining_list = data[1:]
        print_elements(remaining_list)

# Запускаю функцию
print_elements(my_list)

# GitHub: https://github.com/lanaabozina/Topic_4_lesson_14.git