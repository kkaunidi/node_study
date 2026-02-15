#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Скрипт для проверки вхождения ключей из файла key.txt в текст из файла text.txt
"""


def read_file(filename):
    """Читает содержимое файла и возвращает его как строку"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден")
        return None
    except Exception as e:
        print(f"Ошибка при чтении файла '{filename}': {e}")
        return None


def get_keys(key_content):
    """Извлекает ключи из содержимого файла key.txt (по одному ключу на строку)"""
    if key_content is None:
        return []
    # Разбиваем на строки и удаляем пустые строки и пробелы
    keys = [line.strip() for line in key_content.split('\n') if line.strip()]
    return keys


def check_key_occurrences(text, keys):
    """
    Проверяет вхождение каждого ключа в текст
    Возвращает словарь с результатами: {ключ: количество_вхождений}
    """
    results = {}
    text_lower = text.lower()  # Приводим текст к нижнему регистру для поиска без учета регистра
    
    for key in keys:
        key_lower = key.lower()
        count = text_lower.count(key_lower)
        results[key] = count
    
    return results


def print_results(results):
    """Выводит результаты проверки в удобном формате"""
    print("\n" + "="*70)
    print("РЕЗУЛЬТАТЫ ПРОВЕРКИ ВХОЖДЕНИЯ КЛЮЧЕЙ")
    print("="*70 + "\n")
    
    found_keys = {k: v for k, v in results.items() if v > 0}
    not_found_keys = {k: v for k, v in results.items() if v == 0}
    
    if found_keys:
        print(f"✓ НАЙДЕНО ({len(found_keys)} ключей):")
        print("-" * 70)
        for key, count in found_keys.items():
            print(f"  '{key}' — найдено {count} раз(а)")
        print()
    
    if not_found_keys:
        print(f"✗ НЕ НАЙДЕНО ({len(not_found_keys)} ключей):")
        print("-" * 70)
        for key in not_found_keys.keys():
            print(f"  '{key}'")
        print()
    
    print("="*70)
    print(f"ИТОГО: {len(found_keys)} из {len(results)} ключей найдено в тексте")
    print("="*70 + "\n")


def main():
    """Основная функция программы"""
    # Имена файлов
    key_file = 'key.txt'
    text_file = 'text.txt'
    
    print("Загрузка файлов...")
    
    # Читаем файлы
    key_content = read_file(key_file)
    text_content = read_file(text_file)
    
    if key_content is None or text_content is None:
        print("Не удалось загрузить файлы. Проверьте их наличие.")
        return
    
    # Извлекаем ключи
    keys = get_keys(key_content)
    print(f"Загружено {len(keys)} ключей для проверки\n")
    
    if not keys:
        print("Не найдено ни одного ключа в файле key.txt")
        return
    
    # Проверяем вхождения
    results = check_key_occurrences(text_content, keys)
    
    # Выводим результаты
    print_results(results)


if __name__ == "__main__":
    main()
