import csv

# Создаём список с различными значениями
my_list = [1, 2, 3, "яблоко", "банан", True, 42, "Python"]

# Проходим по списку и выводим каждое значение
for item in my_list:
    print(item)

# Альтернативный способ с индексами
print("\nС использованием индексов:")
for i in range(len(my_list)):
    print(f"Элемент {i}: {my_list[i]}")

# Ещё один способ с enumerate (индекс и значение)


print("\nС использованием enumerate:")
for index, value in enumerate(my_list):
    print(f"{index} -> {value}")

# Сохраняем список в CSV файл
with open('output.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    
    # Записываем заголовок
    writer.writerow(['Значение'])
    
    # Записываем каждый элемент списка в отдельную строку
    for item in my_list:
        writer.writerow([item])

print("\nСписок успешно сохранён в файл 'output.csv'")