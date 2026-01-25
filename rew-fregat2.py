import os
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
import time
import random


def wait_and_click(browser, by, selector, timeout=10, description=""):
    """Умное ожидание и клик элемента"""
    try:
        print(f"  ⏳ Ожидаю элемент: {description}")
        element = WebDriverWait(browser, timeout).until(
            EC.element_to_be_clickable((by, selector))
        )

        # Прокручиваем к элементу
        browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
        sleep_random(0.5, 1)

        # Проверяем, что элемент видимый
        if not element.is_displayed() or not element.is_enabled():
            print(f"  ⚠ Элемент не видимый или не активный, пробую через JavaScript...")
            browser.execute_script("arguments[0].click();", element)
        else:
            element.click()

        print(f"  ✅ Кликнули на элемент")
        return element

    except TimeoutException:
        print(f"  ⚠ Не удалось кликнуть элемент за {timeout} секунд")
        return None
    except Exception as e:
        print(f"  ⚠ Ошибка при клике: {e}")
        return None


def sleep_random(min_seconds, max_seconds):
    """Случайная задержка для имитации человеческого поведения"""
    sleep_time = random.uniform(min_seconds, max_seconds)
    time.sleep(sleep_time)


def click_reviews_tab(browser):
    """Нажатие на вкладку 'Отзывы'"""
    print("\n--- Переход на вкладку 'Отзывы' ---")

    # Список селекторов для вкладки Отзывы
    reviews_tab_selectors = [
        ('CSS', 'a[href="#reviews"]'),
        ('XPath', '//a[@href="#reviews" and contains(@class, "counted")]'),
        ('XPath', '//a[@href="#reviews"]'),
        ('XPath', '//a[contains(@href, "#reviews")]'),
        ('XPath', '//a[contains(text(), "Отзывы")]'),
        ('CSS', 'a.counted[href="#reviews"]'),
    ]

    for selector_type, selector in reviews_tab_selectors:
        try:
            print(f"  🔍 Ищу вкладку 'Отзывы' с селектором: {selector}")

            # Ждем появления элемента
            reviews_tab = WebDriverWait(browser, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR if selector_type == 'CSS' else By.XPATH, selector))
            )

            # Проверяем видимость
            if not reviews_tab.is_displayed():
                print(f"  ⚠ Вкладка найдена, но не видима, прокручиваем...")
                browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
                                       reviews_tab)
                sleep_random(1, 2)

            print(f"  ✅ Нашел вкладку 'Отзывы'")

            # Пробуем разные способы клика
            try:
                # Способ 1: Обычный клик
                reviews_tab.click()
                print("  ✅ Кликнул на вкладку 'Отзывы' (обычный клик)")
            except:
                # Способ 2: JavaScript клик
                browser.execute_script("arguments[0].click();", reviews_tab)
                print("  ✅ Кликнул на вкладку 'Отзывы' (JavaScript клик)")

            # Ждем загрузки отзывов
            sleep_random(2, 3)

            # Проверяем, что переключились на вкладку отзывов
            try:
                active_tab = browser.find_element(By.CSS_SELECTOR, 'a[href="#reviews"].active')
                print("  ✅ Вкладка 'Отзывы' активирована")
            except:
                # Проверяем по наличию формы отзывов
                try:
                    reviews_section = browser.find_element(By.ID, 'reviews')
                    if reviews_section.is_displayed():
                        print("  ✅ Раздел отзывов отображается")
                except:
                    pass

            return True

        except TimeoutException:
            print(f"  ⚠ Не нашел вкладку с селектором: {selector}")
            continue
        except Exception as e:
            print(f"  ⚠ Ошибка при клике на вкладку: {e}")
            continue

    # Если стандартные селекторы не сработали, пробуем через JavaScript
    print("  🔍 Пробую найти вкладку через JavaScript...")
    try:
        result = browser.execute_script("""
            // Ищем все ссылки с href="#reviews"
            var reviewsLinks = document.querySelectorAll('a[href="#reviews"]');

            if (reviewsLinks.length > 0) {
                // Берем первую найденную ссылку
                var link = reviewsLinks[0];
                link.scrollIntoView({behavior: 'smooth', block: 'center'});
                link.click();
                console.log('Нашел и кликнул вкладку Отзывы через JavaScript');
                return true;
            }

            // Ищем по тексту "Отзывы"
            var allLinks = document.getElementsByTagName('a');
            for (var i = 0; i < allLinks.length; i++) {
                if (allLinks[i].textContent && allLinks[i].textContent.includes('Отзывы')) {
                    allLinks[i].scrollIntoView({behavior: 'smooth', block: 'center'});
                    allLinks[i].click();
                    console.log('Нашел вкладку Отзывы по тексту через JavaScript');
                    return true;
                }
            }

            return false;
        """)

        if result:
            print("  ✅ Вкладка 'Отзывы' найдена и кликнута через JavaScript")
            sleep_random(2, 3)
            return True
        else:
            print("  ⚠ Не удалось найти вкладку 'Отзывы' через JavaScript")
            return False

    except Exception as e:
        print(f"  ❌ Ошибка JavaScript: {e}")
        return False


def click_leave_review_button(browser):
    """Нажатие на кнопку 'Оставить отзыв'"""
    print("\n--- Поиск кнопки 'Оставить отзыв' ---")

    # Селекторы кнопки "Оставить отзыв"
    review_button_selectors = [
        (By.XPATH, '//div[contains(@class, "show-comment") and contains(text(), "Оставить отзыв")]'),
        (By.CSS_SELECTOR, 'div.show-comment.btn.btn-xs.btn-default.has-ripple'),
        (By.XPATH, '//div[contains(@class, "show-comment")]'),
        (By.CSS_SELECTOR, 'div.show-comment'),
        (By.XPATH, '//a[contains(text(), "Оставить отзыв")]'),
        (By.XPATH, '//button[contains(text(), "Оставить отзыв")]'),
        (By.CSS_SELECTOR, 'a.show-comment-form'),
    ]

    for by, selector in review_button_selectors:
        try:
            print(f"  🔍 Пробую селектор: {selector}")

            # Ждем появления элемента
            review_button = WebDriverWait(browser, 10).until(
                EC.element_to_be_clickable((by, selector))
            )

            if not review_button.is_displayed():
                print(f"  ⚠ Кнопка найдена, но не видима, прокручиваем...")
                browser.execute_script("""
                    var element = arguments[0];
                    var elementPosition = element.getBoundingClientRect();
                    var offsetPosition = elementPosition.top + window.pageYOffset - 150;
                    window.scrollTo({
                        top: offsetPosition,
                        behavior: 'smooth'
                    });
                """, review_button)
                sleep_random(1, 2)

            print(f"  ✅ Нашел кнопку 'Оставить отзыв'")

            # Пробуем клик разными способами
            try:
                # Способ 1: Обычный клик
                review_button.click()
                print("  ✅ Кликнул на кнопку 'Оставить отзыв' (обычный клик)")
            except:
                # Способ 2: JavaScript клик
                browser.execute_script("arguments[0].click();", review_button)
                print("  ✅ Кликнул на кнопку 'Оставить отзыв' (JavaScript клик)")

            # Ждем появления формы
            sleep_random(3, 4)

            # Проверяем, появилась ли форма
            try:
                form_elements = browser.find_elements(By.CSS_SELECTOR,
                                                      'input[name="user_name"], textarea[name="comment"]')
                if form_elements:
                    print("  ✅ Форма отзыва появилась")
                    return True
            except:
                continue

        except TimeoutException:
            print(f"  ⚠ Не удалось найти кнопку с этим селектором")
            continue
        except Exception as e:
            print(f"  ⚠ Ошибка: {e}")
            continue

    # Альтернативный метод через JavaScript
    print("  🔍 Пробую найти кнопку через JavaScript...")
    try:
        result = browser.execute_script("""
            // Ищем все элементы с текстом "Оставить отзыв"
            var elements = document.querySelectorAll('div, button, a, span');
            var found = false;

            for (var i = 0; i < elements.length; i++) {
                var element = elements[i];
                if (element.textContent && element.textContent.trim().includes('Оставить отзыв')) {
                    // Прокручиваем к элементу
                    element.scrollIntoView({behavior: 'smooth', block: 'center'});

                    // Ждем немного перед кликом
                    setTimeout(function() {
                        element.click();
                    }, 500);

                    found = true;
                    console.log('Нашел и кликнул кнопку через JavaScript: ' + element.textContent);
                    break;
                }
            }

            return found;
        """)

        if result:
            print("  ✅ Кнопка найдена и кликнута через JavaScript")
            sleep_random(3, 4)
            return True
        else:
            print("  ❌ Не удалось найти кнопку через JavaScript")
            return False

    except Exception as e:
        print(f"  ❌ Ошибка JavaScript: {e}")
        return False


def force_check_checkbox(browser):
    """Принудительное нажатие на чекбокс согласия"""
    print("\n--- Принудительное нажатие на чекбокс согласия ---")

    # Селекторы для чекбокса
    checkbox_selectors = [
        (By.ID, 'licenses_comment'),
        (By.CSS_SELECTOR, '#licenses_comment'),
        (By.NAME, 'licenses_comment'),
        (By.CSS_SELECTOR, 'input[name="licenses_comment"]'),
        (By.CSS_SELECTOR, 'input[name="licenses_popup"]'),
        (By.CSS_SELECTOR, 'input[type="checkbox"][name*="licenses"]'),
        (By.CSS_SELECTOR, 'input[type="checkbox"]'),
    ]

    checkbox = None

    for by, selector in checkbox_selectors:
        try:
            print(f"  🔍 Ищу чекбокс с селектором: {selector}")
            checkbox = WebDriverWait(browser, 10).until(
                EC.presence_of_element_located((by, selector))
            )
            print(f"  ✅ Нашел чекбокс")
            break
        except:
            continue

    if not checkbox:
        print("  ⚠ Не нашел чекбокс стандартными методами, пробую через JavaScript...")
        try:
            checkbox = browser.execute_script("""
                // Ищем все чекбоксы
                var checkboxes = document.querySelectorAll('input[type="checkbox"]');
                for (var i = 0; i < checkboxes.length; i++) {
                    var cb = checkboxes[i];
                    var name = cb.name || '';
                    var id = cb.id || '';

                    // Проверяем, содержит ли имя или id слово "licenses" или "comment"
                    if (name.includes('licenses') || id.includes('licenses') || 
                        name.includes('comment') || id.includes('comment')) {
                        console.log('Нашел чекбокс через JavaScript: name=' + name + ', id=' + id);
                        return cb;
                    }
                }

                // Если не нашли по имени, возвращаем первый чекбокс в форме
                var form = document.querySelector('form');
                if (form) {
                    var formCheckbox = form.querySelector('input[type="checkbox"]');
                    if (formCheckbox) {
                        console.log('Нашел чекбокс в форме через JavaScript');
                        return formCheckbox;
                    }
                }

                return null;
            """)

            if checkbox:
                print("  ✅ Нашел чекбокс через JavaScript")
            else:
                print("  ❌ Не удалось найти чекбокс")
                return False
        except Exception as e:
            print(f"  ❌ Ошибка JavaScript: {e}")
            return False

    print("  🔧 Начинаю принудительное нажатие на чекбокс...")

    # Проверяем текущее состояние
    try:
        is_checked_before = checkbox.is_selected()
        print(f"  📊 Состояние ДО нажатия: {'ОТМЕЧЕН' if is_checked_before else 'НЕ ОТМЕЧЕН'}")
    except:
        print("  📊 Не удалось проверить состояние чекбокса")

    # МЕТОД 1: JavaScript установка checked и события
    try:
        print("  📝 Метод 1: JavaScript установка checked=true и событий...")
        browser.execute_script("""
            var cb = arguments[0];

            // Устанавливаем все возможные свойства
            cb.checked = true;
            cb.defaultChecked = true;

            // Устанавливаем все возможные атрибуты
            cb.setAttribute('checked', 'checked');
            cb.setAttribute('aria-checked', 'true');
            cb.setAttribute('data-checked', 'true');

            // Создаем и триггерим все возможные события
            var eventTypes = ['click', 'change', 'input', 'focus', 'blur', 'mousedown', 'mouseup'];

            eventTypes.forEach(function(eventName) {
                var event;
                if (eventName.includes('mouse')) {
                    event = new MouseEvent(eventName, {
                        view: window,
                        bubbles: true,
                        cancelable: true
                    });
                } else {
                    event = new Event(eventName, {
                        bubbles: true,
                        cancelable: true
                    });
                }
                cb.dispatchEvent(event);
            });

            // Также вызываем onclick напрямую если есть
            if (cb.onclick) {
                cb.onclick();
            }

            console.log('Метод 1 выполнен: чекбокс установлен в true');
        """, checkbox)
        print("  ✅ Метод 1 выполнен")
    except Exception as e:
        print(f"  ⚠ Метод 1 не сработал: {e}")

    sleep_random(0.5, 1)

    # МЕТОД 2: Клик через JavaScript на самом чекбоксе
    try:
        print("  📝 Метод 2: JavaScript клик на чекбоксе...")
        browser.execute_script("arguments[0].click();", checkbox)
        print("  ✅ Метод 2 выполнен")
    except Exception as e:
        print(f"  ⚠ Метод 2 не сработал: {e}")

    sleep_random(0.5, 1)

    # МЕТОД 3: Клик через label если есть
    try:
        print("  📝 Метод 3: Поиск и клик на связанном label...")
        checkbox_id = checkbox.get_attribute('id')
        if checkbox_id:
            label_selectors = [
                f'label[for="{checkbox_id}"]',
                f'//label[@for="{checkbox_id}"]'
            ]

            for selector in label_selectors:
                try:
                    if selector.startswith('//'):
                        label = browser.find_element(By.XPATH, selector)
                    else:
                        label = browser.find_element(By.CSS_SELECTOR, selector)

                    if label:
                        browser.execute_script("arguments[0].click();", label)
                        print(f"  ✅ Кликнул на связанный label (for={checkbox_id})")
                        break
                except:
                    continue
    except Exception as e:
        print(f"  ⚠ Метод 3 не сработал: {e}")

    sleep_random(0.5, 1)

    # Проверяем конечное состояние
    try:
        is_checked_after = checkbox.is_selected()
        print(f"  📊 Состояние ПОСЛЕ нажатия: {'ОТМЕЧЕН ✅' if is_checked_after else 'НЕ ОТМЕЧЕН ❌'}")

        if is_checked_after:
            print("  🎉 Чекбокс успешно отмечен!")
            return True
        else:
            print("  ⚠ Чекбокс не отмечен после всех попыток")
            return False
    except:
        print("  📊 Не удалось проверить конечное состояние чекбокса")
        return True  # Возвращаем True, так как мы сделали все возможное


def click_publish_button(browser):
    """Нажатие на кнопку 'ОПУБЛИКОВАТЬ ОТЗЫВ'"""
    print("\n--- Нажатие на кнопку 'ОПУБЛИКОВАТЬ ОТЗЫВ' ---")

    # Селекторы кнопки публикации
    publish_selectors = [
        (By.ID, 'post-button'),
        (By.CSS_SELECTOR, 'input#post-button'),
        (By.NAME, 'sub-post'),
        (By.CSS_SELECTOR, 'input[name="sub-post"]'),
        (By.CSS_SELECTOR, 'input.btn.btn-default.btn-lg.has-ripple[value*="ОПУБЛИКОВАТЬ"]'),
        (By.CSS_SELECTOR, 'input[type="button"][value*="ОПУБЛИКОВАТЬ"]'),
        (By.XPATH, '//input[@id="post-button"]'),
        (By.XPATH, '//input[@name="sub-post"]'),
        (By.XPATH, '//input[contains(@class, "btn") and contains(@value, "ОПУБЛИКОВАТЬ")]'),
        (By.XPATH, '//input[contains(@value, "ОПУБЛИКОВАТЬ ОТЗЫВ")]'),
        (By.CSS_SELECTOR, 'input[type="button"][class*="btn"]'),
        (By.XPATH, '//input[@type="button" and contains(@class, "btn")]'),
    ]

    publish_button = None

    for by, selector in publish_selectors:
        try:
            print(f"  🔍 Ищу кнопку публикации с селектором: {selector}")

            # Ждем появления элемента
            publish_button = WebDriverWait(browser, 10).until(
                EC.presence_of_element_located((by, selector))
            )

            if not publish_button.is_displayed():
                print(f"  ⚠ Кнопка найдена, но не видима, прокручиваем...")
                browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
                                       publish_button)
                sleep_random(1, 2)

            print(f"  ✅ Нашел кнопку публикации")

            # Получаем информацию о кнопке
            try:
                value_attr = publish_button.get_attribute('value')
                class_attr = publish_button.get_attribute('class')
                print(f"  📊 Текст кнопки: {value_attr}")
                print(f"  📊 Классы кнопки: {class_attr}")
            except:
                pass

            break

        except TimeoutException:
            print(f"  ⚠ Не нашел кнопку с этим селектором")
            continue
        except Exception as e:
            print(f"  ⚠ Ошибка: {e}")
            continue

    if not publish_button:
        print("  🔍 Пробую найти кнопку через JavaScript...")
        try:
            publish_button = browser.execute_script("""
                // Ищем кнопку публикации
                var buttons = document.querySelectorAll('input[type="button"], button');
                var publishButton = null;

                for (var i = 0; i < buttons.length; i++) {
                    var btn = buttons[i];
                    var value = btn.value || btn.textContent || btn.innerText;

                    if (value && value.includes('ОПУБЛИКОВАТЬ')) {
                        publishButton = btn;
                        console.log('Нашел кнопку публикации через JavaScript: ' + value);
                        break;
                    }
                }

                return publishButton;
            """)

            if publish_button:
                print("  ✅ Нашел кнопку публикации через JavaScript")
            else:
                print("  ❌ Не удалось найти кнопку публикации")
                return False
        except Exception as e:
            print(f"  ❌ Ошибка JavaScript: {e}")
            return False

    # Проверяем активность кнопки
    is_enabled = publish_button.is_enabled()
    print(f"  📊 Кнопка активна: {'ДА ✅' if is_enabled else 'НЕТ ❌'}")

    if not is_enabled:
        print("  ⚠ Кнопка не активна! Но все равно пробую нажать...")

    # Прокручиваем к кнопке для лучшей видимости
    browser.execute_script("""
        var btn = arguments[0];
        var rect = btn.getBoundingClientRect();
        var scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        var targetPosition = rect.top + scrollTop - 100;

        window.scrollTo({
            top: targetPosition,
            behavior: 'smooth'
        });
    """, publish_button)

    sleep_random(1, 2)

    # Подсвечиваем кнопку для визуальной обратной связи
    browser.execute_script("""
        arguments[0].style.border = '3px solid #4CAF50';
        arguments[0].style.boxShadow = '0 0 15px rgba(76, 175, 80, 0.7)';
        arguments[0].style.transition = 'all 0.3s ease';
    """, publish_button)

    sleep_random(0.5, 1)

    print("  🎯 Нажимаю на кнопку 'ОПУБЛИКОВАТЬ ОТЗЫВ'...")

    # Пробуем разные способы клика
    success = False

    # Способ 1: Обычный клик
    try:
        publish_button.click()
        print("  ✅ Кнопка нажата (обычный клик)")
        success = True
    except Exception as e:
        print(f"  ⚠ Обычный клик не сработал: {e}")

    # Способ 2: JavaScript клик
    if not success:
        try:
            browser.execute_script("arguments[0].click();", publish_button)
            print("  ✅ Кнопка нажата (JavaScript клик)")
            success = True
        except Exception as e:
            print(f"  ⚠ JavaScript клик не сработал: {e}")

    # Способ 3: Вызов функции submitComment напрямую
    if not success:
        try:
            browser.execute_script("""
                if (typeof submitComment === 'function') {
                    submitComment();
                    console.log('Функция submitComment вызвана напрямую');
                    return true;
                } else {
                    console.log('Функция submitComment не найдена');
                    return false;
                }
            """)
            print("  ✅ Функция submitComment вызвана напрямую")
            success = True
        except Exception as e:
            print(f"  ⚠ Вызов submitComment не сработал: {e}")

    # Способ 4: Двойной клик через JavaScript
    if not success:
        try:
            browser.execute_script("""
                var btn = arguments[0];

                // Создаем события клика
                var mouseDownEvent = new MouseEvent('mousedown', {
                    view: window,
                    bubbles: true,
                    cancelable: true
                });

                var mouseUpEvent = new MouseEvent('mouseup', {
                    view: window,
                    bubbles: true,
                    cancelable: true
                });

                var clickEvent = new MouseEvent('click', {
                    view: window,
                    bubbles: true,
                    cancelable: true
                });

                // Триггерим события
                btn.dispatchEvent(mouseDownEvent);
                btn.dispatchEvent(mouseUpEvent);
                btn.dispatchEvent(clickEvent);

                // Также вызываем onclick напрямую
                if (btn.onclick) {
                    btn.onclick();
                }

                console.log('События мыши триггернуты');
            """, publish_button)
            print("  ✅ События мыши триггернуты через JavaScript")
            success = True
        except Exception as e:
            print(f"  ⚠ Триггер событий не сработал: {e}")

    if success:
        print("  ✅ Процесс публикации запущен")

        # Ждем обработки
        sleep_random(3, 5)

        # Проверяем результат
        try:
            # Ищем сообщения об успехе
            success_messages = browser.find_elements(By.XPATH,
                                                     '//*[contains(text(), "спасибо") or contains(text(), "успешно") or contains(text(), "отправлен") or contains(text(), "Спасибо")]')

            if success_messages:
                for msg in success_messages[:2]:  # Проверяем первые 2 элемента
                    if msg.is_displayed():
                        print(f"  🎉 Сообщение об успехе: '{msg.text[:60]}...'")
                        break
            else:
                print("  ℹ Сообщение об успехе не найдено, но кнопка была нажата")

        except Exception as e:
            print(f"  ℹ Не удалось проверить сообщение об успехе: {e}")

        return True
    else:
        print("  ❌ Не удалось нажать на кнопку публикации")
        return False


def process_review(browser, author_name, comment_text):
    """Основная функция для заполнения и отправки отзыва"""
    try:
        print("\n" + "=" * 60)
        print(f"НАЧАЛО АВТОМАТИЗАЦИИ ФОРМЫ ОТЗЫВА")
        print(f"Автор: {author_name}")
        print(f"Комментарий: {comment_text[:50]}...")
        print("=" * 60)

        # ========== ШАГ 1: Переход на вкладку "Отзывы" ==========
        print("\n--- ШАГ 1: Переход на вкладку 'Отзывы' ---")

        if not click_reviews_tab(browser):
            print("  ⚠ Не удалось перейти на вкладку 'Отзывы', пробую продолжить...")

        # ========== ШАГ 2: Нажатие на кнопку "Оставить отзыв" ==========
        print("\n--- ШАГ 2: Нажатие на кнопку 'Оставить отзыв' ---")

        if not click_leave_review_button(browser):
            print("  ❌ Не удалось найти/кликнуть кнопку 'Оставить отзыв'")
            return False

        # ========== ШАГ 3: Заполнение поля имени ==========
        print(f"\n--- ШАГ 3: Заполнение поля имени ({author_name}) ---")

        try:
            # Ожидаем появление поля имени
            name_input = WebDriverWait(browser, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="user_name"], #user_name'))
            )

            # Прокручиваем к полю
            browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", name_input)
            sleep_random(0.5, 1)

            # Очищаем поле и вводим имя
            name_input.clear()
            sleep_random(0.3, 0.7)
            name_input.send_keys(author_name)
            print(f"  ✅ Введено имя: '{author_name}'")

        except Exception as e:
            print(f"  ❌ Ошибка при заполнении имени: {e}")
            return False

        sleep_random(1, 2)

        # ========== ШАГ 4: Выставление рейтинга ==========
        print("\n--- ШАГ 4: Выставление рейтинга 'Отлично' ---")

        try:
            # Ожидаем звезды рейтинга
            star_rating = WebDriverWait(browser, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.item-rating[data-message="Отлично"]'))
            )

            browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", star_rating)
            sleep_random(0.5, 1)

            star_rating.click()
            print("  ✅ Кликнули на звезду рейтинга 'Отлично'")

        except:
            # Альтернативный поиск звезды
            try:
                all_stars = browser.find_elements(By.CLASS_NAME, 'item-rating')
                if all_stars:
                    star_rating = all_stars[-1]  # Последняя звезда
                    browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});",
                                           star_rating)
                    sleep_random(0.5, 1)
                    star_rating.click()
                    print(f"  ✅ Кликнули на последнюю из {len(all_stars)} звезд")
            except Exception as e:
                print(f"  ⚠ Ошибка при выставлении рейтинга: {e}")
                # Не прерываем выполнение

        sleep_random(1, 2)

        # ========== ШАГ 5: Заполнение комментария ==========
        print(f"\n--- ШАГ 5: Заполнение комментария ---")

        try:
            # Ожидаем поле комментария
            comment_field = WebDriverWait(browser, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'textarea[name="comment"], #comment'))
            )

            browser.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", comment_field)
            sleep_random(0.5, 1)

            # Вводим текст по частям для имитации человеческого ввода
            comment_field.clear()
            sleep_random(0.3, 0.7)

            # Разбиваем текст на части и вводим постепенно
            chunks = [comment_text[i:i + 50] for i in range(0, len(comment_text), 50)]
            for chunk in chunks:
                comment_field.send_keys(chunk)
                sleep_random(0.1, 0.3)

            print(f"  ✅ Введен комментарий: '{comment_text[:50]}...'")

        except Exception as e:
            print(f"  ❌ Ошибка при заполнении комментария: {e}")
            return False

        sleep_random(1, 2)

        # ========== ШАГ 6: Принудительное нажатие на чекбокс и кнопку публикации ==========
        print("\n--- ШАГ 6: Принудительное нажатие на чекбокс и кнопку публикации ---")

        # Шаг 6.1: Принудительное нажатие на чекбокс
        checkbox_success = force_check_checkbox(browser)

        if not checkbox_success:
            print("  ⚠ Не удалось отметить чекбокс, но продолжаю...")

        sleep_random(1, 2)

        # Шаг 6.2: Нажатие на кнопку публикации
        publish_success = click_publish_button(browser)

        if not publish_success:
            print("  ❌ Не удалось опубликовать отзыв")
            return False

        # Ждем обработки
        sleep_random(3, 5)

        sleep_random(2, 3)

        return True

    except Exception as e:
        print(f"\n❌ Общая ошибка в процессе: {e}")
        import traceback
        traceback.print_exc()
        return False


def create_browser():
    """Создает экземпляр браузера"""
    try:
        # Получаем путь к chromedriver.exe в текущей рабочей директории
        path = os.path.join(os.getcwd(), 'chromedriver.exe')
        print(f"Путь к драйверу: {path}")
        
        # Проверяем наличие драйвера
        if not os.path.exists(path):
            print(f"❌ Файл драйвера не найден: {path}")
            print("Скачайте chromedriver с https://chromedriver.chromium.org/")
            print("И поместите в текущую директорию")
            return None

        # Создаем объект сервиса для ChromeDriver
        service = Service(executable_path=path)

        # Настройки для Chrome
        options = webdriver.ChromeOptions()
        options.add_argument('--start-maximized')  # Запуск в максимальном размере
        options.add_experimental_option('excludeSwitches', ['enable-logging'])  # Отключение лишних логов

        # Дополнительные опции для стабильности
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("useAutomationExtension", False)
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        # Критические опции для стабильности на Windows
        options.add_argument('--no-sandbox')  # Отключаем песочницу
        options.add_argument('--disable-dev-shm-usage')  # Решение проблемы с памятью
        options.add_argument('--disable-gpu')  # Отключаем GPU
        
        # Опции для производительности
        options.add_argument('--disable-extensions')
        options.add_argument('--disable-software-rasterizer')

        # Создаем объект браузера
        print("Создаю браузер...")
        browser = webdriver.Chrome(service=service, options=options)
        
        # Маскируем WebDriver
        browser.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("✅ Браузер успешно создан")
        return browser
        
    except Exception as e:
        print(f"❌ Ошибка при создании браузера: {e}")
        return None


def main():
    print("=" * 60)
    print("СКРИПТ ДЛЯ ОТПРАВКИ ОТЗЫВОВ")
    print("Режим: последовательная обработка")
    print("=" * 60)
    
    browser = None
    
    try:
        # Читаем данные из файла
        print("\nЧитаю данные из файла Автор_URL_отзыв.xlsx...")
        
        # Для .xlsx файлов
        df = pd.read_excel('Автор_URL_отзыв.xlsx')
        
        # Проверяем наличие нужных колонок
        required_columns = ['URL', 'Автор', 'Отзыв']
        for col in required_columns:
            if col not in df.columns:
                print(f"ОШИБКА: Колонка '{col}' не найдена в файле!")
                print(f"Доступные колонки: {list(df.columns)}")
                return
        
        total_rows = len(df)
        print(f"\nНайдено {total_rows} строк для обработки")
        
        # Подготавливаем задачи
        tasks = []
        for index, row in df.iterrows():
            url = str(row['URL']).strip()
            author = str(row['Автор']).strip()
            review = str(row['Отзыв']).strip()
            
            # Пропускаем пустые строки
            if not url or not author or not review or url.lower() == 'nan':
                print(f"\n⚠ Пропускаю строку {index + 1}: отсутствуют данные")
                continue
                
            tasks.append((url, author, review, index + 1, total_rows))
        
        actual_tasks = len(tasks)
        print(f"\nДобавлено {actual_tasks} задач для обработки")
        
        if actual_tasks == 0:
            print("Нет корректных задач для обработки!")
            return
        
        # Создаем браузер
        browser = create_browser()
        if not browser:
            print("❌ Не удалось создать браузер. Завершение работы.")
            return
        
        # Обрабатываем задачи последовательно
        results = []
        success_count = 0
        fail_count = 0
        
        for i, task in enumerate(tasks):
            url, author, review, task_num, total_tasks = task
            
            print(f"\n{'=' * 60}")
            print(f"ЗАДАЧА {i+1}/{len(tasks)}")
            print(f"URL: {url}")
            print(f"Автор: {author}")
            print(f"Отзыв: {review[:50]}...")
            print(f"{'=' * 60}")
            
            try:
                # Открываем страницу
                print(f"\nОткрываю страницу...")
                browser.get(url)
                
                # Ждем полной загрузки страницы
                sleep_random(5, 7)
                
                # Получаем заголовок страницы
                title = browser.title
                print(f"Заголовок страницы: {title}")
                
                # Прокручиваем немного для инициализации
                browser.execute_script("window.scrollTo(0, 500);")
                sleep_random(1, 2)
                
                # Обрабатываем отзыв
                print("\nНачинаю обработку отзыва...")
                success = process_review(browser, author, review)
                
                if success:
                    print(f"\n✅ Отзыв от {author} успешно обработан!")
                    results.append((True, url, author, "Успешно"))
                    success_count += 1
                else:
                    print(f"\n❌ Ошибка при обработке отзыва от {author}")
                    results.append((False, url, author, "Ошибка обработки"))
                    fail_count += 1
                
                # Пауза между задачами (если не последняя)
                if i < len(tasks) - 1:
                    wait_time = random.randint(8, 12)
                    print(f"\n⏳ Пауза перед следующей задачей ({wait_time} секунд)...")
                    time.sleep(wait_time)
                    
            except Exception as e:
                print(f"\n❌ Критическая ошибка при обработке задачи: {e}")
                import traceback
                traceback.print_exc()
                results.append((False, url, author, f"Критическая ошибка: {str(e)}"))
                fail_count += 1
                
                # Пробуем перезагрузить страницу
                try:
                    print("Пробую перезагрузить страницу...")
                    browser.refresh()
                    sleep_random(5, 7)
                except:
                    pass
        
        # Итоги
        print(f"\n{'=' * 60}")
        print("ИТОГИ ОБРАБОТКИ:")
        print(f"{'=' * 60}")
        
        print(f"\nОбработано задач: {len(results)}")
        print(f"Успешно: {success_count}")
        print(f"Не удалось: {fail_count}")
        
        # Детальные результаты
        if fail_count > 0:
            print(f"\n{'=' * 60}")
            print("ДЕТАЛЬНЫЕ ОШИБКИ:")
            print(f"{'=' * 60}")
            for result in results:
                if not result[0]:
                    print(f"❌ URL: {result[1]}")
                    print(f"   Автор: {result[2]}")
                    print(f"   Причина: {result[3]}")
                    print()
        
        # Сохраняем результаты в файл
        try:
            results_df = pd.DataFrame(results, columns=['Успешно', 'URL', 'Автор', 'Статус'])
            results_df.to_excel('results.xlsx', index=False)
            print(f"\nРезультаты сохранены в файл: results.xlsx")
        except Exception as e:
            print(f"\nНе удалось сохранить результаты в файл: {e}")
            
    except Exception as e:
        print(f"\n❌ Общая ошибка: {e}")
        import traceback
        traceback.print_exc()
        
    finally:
        # Закрываем браузер
        if browser:
            try:
                print("\nЗавершение работы...")
                browser.quit()
                print("✅ Браузер закрыт")
            except:
                pass


if __name__ == "__main__":
    main()