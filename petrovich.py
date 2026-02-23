import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
from threading import Lock

# Блокировка для безопасного вывода в консоль
print_lock = Lock()


def safe_print(message):
    """Потокобезопасный вывод в консоль"""
    with print_lock:
        print(message)


def create_driver():
    """Создание нового экземпляра браузера для каждого потока"""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    # Можно добавить headless режим для ускорения
    # options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    browser = webdriver.Chrome(service=service, options=options)
    browser.maximize_window()
    return browser


def process_product(product_data):
    """Обработка одного товара в отдельном потоке"""
    card_number, product_url = product_data
    browser = None

    try:
        safe_print(f"\n🔄 Поток {card_number}: Запуск обработки...")

        # Создаем новый браузер для этого потока
        browser = create_driver()

        safe_print(f"🌐 Поток {card_number}: Переход на {product_url}")
        browser.get(product_url)
        time.sleep(3)

        # Получаем данные
        title = browser.title
        h1 = browser.find_element(By.TAG_NAME, 'h1').text

        safe_print(f"✅ Поток {card_number}: Успешно обработан - {h1}")

        return {
            'card_number': card_number,
            'url': product_url,
            'title': title,
            'h1': h1,
            'success': True
        }

    except Exception as e:
        safe_print(f"❌ Поток {card_number}: Ошибка - {e}")
        return {
            'card_number': card_number,
            'url': product_url,
            'title': '',
            'h1': '',
            'success': False,
            'error': str(e)
        }

    finally:
        # Закрываем браузер после обработки
        if browser:
            try:
                browser.quit()
                safe_print(f"🔒 Поток {card_number}: Браузер закрыт")
            except:
                pass


def get_unique_products(url, max_products=10):
    """Получение списка уникальных URL товаров"""
    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service)
    browser.maximize_window()

    try:
        print(f"🌍 Переходим на: {url}")
        browser.get(url)
        time.sleep(3)

        # Закрываем cookie-баннер
        try:
            cookie_banner = WebDriverWait(browser, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR,
                                            '[data-test="cookie-consent-banner"] button, .cookie-consent-banner button, [class*="cookie"] button'))
            )
            cookie_banner.click()
            print("🍪 Cookie-баннер закрыт")
            time.sleep(1)
        except:
            print("🍪 Cookie-баннер не найден или уже закрыт")

        # Ждем загрузки карточек
        print("⏳ Ждем загрузки карточек товаров...")
        time.sleep(3)

        # Находим все ссылки на товары
        product_links = browser.find_elements(By.XPATH, '//a[contains(@href, "/product/")]')
        print(f"📦 Найдено всех ссылок на товары: {len(product_links)}")

        # Собираем уникальные URL
        unique_urls = []
        seen_urls = set()

        for link in product_links:
            url = link.get_attribute('href')
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_urls.append(url)
                print(f"    ✔️ Уникальный товар: {url}")

        print(f"📊 Уникальных товаров: {len(unique_urls)}")

        # Возвращаем первые max_products товаров с нумерацией
        products = [(i + 1, url) for i, url in enumerate(unique_urls[:max_products])]
        print(f"🎯 Будем обрабатывать первых {len(products)} уникальных карточек")

        return products

    finally:
        browser.quit()


def main():
    """Основная функция с многопоточной обработкой"""

    start_time = time.time()

    # Получаем список уникальных товаров
    catalog_url = "https://petrovich.ru/catalog/285395962/"
    products = get_unique_products(catalog_url, max_products=10)

    # Количество параллельных потоков (не более 5-7 для стабильности)
    max_workers = 10
    print(f"\n🚀 Запускаем обработку в {max_workers} потока(ов)...\n")

    results = []

    # Используем ThreadPoolExecutor для параллельной обработки
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Отправляем задачи в пул потоков
        future_to_product = {executor.submit(process_product, product): product
                             for product in products}

        # Собираем результаты по мере завершения
        for future in as_completed(future_to_product):
            product = future_to_product[future]
            try:
                result = future.result()
                results.append(result)
            except Exception as exc:
                safe_print(f'❌ Товар {product[0]} вызвал исключение: {exc}')
                results.append({
                    'card_number': product[0],
                    'url': product[1],
                    'title': '',
                    'h1': '',
                    'success': False,
                    'error': str(exc)
                })

    # Сортируем результаты по номеру карточки
    results.sort(key=lambda x: x['card_number'])

    # Выводим итоговую статистику
    print("\n" + "=" * 60)
    print("📈 ИТОГОВЫЕ РЕЗУЛЬТАТЫ:")
    print("=" * 60)

    successful = sum(1 for r in results if r['success'])
    failed = len(results) - successful

    for result in results:
        status = "✅" if result['success'] else "❌"
        print(f"{status} Карточка {result['card_number']}: {result.get('h1', 'Ошибка')}")

    elapsed_time = time.time() - start_time
    print(f"\n⏱️  Время выполнения: {elapsed_time:.2f} секунд")
    print(f"✅ Успешно обработано: {successful}")
    print(f"❌ Ошибок: {failed}")
    print("=" * 60)

    return results


if __name__ == "__main__":
    results = main()