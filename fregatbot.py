# Установка библиотеки (запустите эту ячейку первой)
#pip install python-telegram-bot==20.7 nest-asyncio

# Код бота для Google Colab (запустите эту ячейку второй)
"""
Простой Telegram бот с меню для лодочного магазина
Адаптировано для Google Colab
"""

import nest_asyncio
import asyncio
import logging
import sys
import io

# Настройка кодировки для Windows консоли
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# Применяем nest_asyncio для работы в Colab
nest_asyncio.apply()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен вашего бота (ЗАМЕНИТЕ НА СВОЙ!)
BOT_TOKEN = '8571456439:AAGawqrJaGiN7xaPEFDounsPnNQCgOxzWg4'

# Функция для создания главного меню
def get_main_menu():
    """Создает клавиатуру с главным меню"""
    keyboard = [
        [InlineKeyboardButton("📞 Позвать оператора", callback_data='operator')],
        [InlineKeyboardButton("🚤 Подобрать лодку", callback_data='select_boat')],
        [InlineKeyboardButton("📥 Скачать прайс-лист", callback_data='price')],
        [InlineKeyboardButton("ℹ️ О нас", callback_data='about')]
    ]
    return InlineKeyboardMarkup(keyboard)

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    welcome_message = (
        f"👋 Здравствуйте, {user.first_name}!\n\n"
        f"Добро пожаловать в магазин лодок. Выберите нужное действие:"
    )

    await update.message.reply_text(
        welcome_message,
        reply_markup=get_main_menu()
    )

# Команда /menu
async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /menu"""
    await update.message.reply_text(
        "📋 Главное меню:",
        reply_markup=get_main_menu()
    )

# Обработчик нажатий на кнопки
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает нажатия на инлайн-кнопки"""
    query = update.callback_query
    await query.answer()

    if query.data == 'operator':
        await query.edit_message_text(
            text="📞 Сейчас оператор свяжется с вами в ближайшее время.\n\n"
                 "Пожалуйста, подождите немного или напишите ваш вопрос.",
            reply_markup=get_main_menu()
        )

    elif query.data == 'select_boat':
        keyboard = [
            [InlineKeyboardButton("🚤 Надувные лодки", callback_data='boat_inflatable')],
            [InlineKeyboardButton("⛵️ Моторные лодки", callback_data='boat_motor')],
            [InlineKeyboardButton("🛶 Гребные лодки", callback_data='boat_rowing')],
            [InlineKeyboardButton("◀️ Назад в меню", callback_data='back_to_menu')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            text="🚤 Выберите тип лодки:",
            reply_markup=reply_markup
        )

    elif query.data == 'boat_inflatable':
        await query.edit_message_text(
            text="🚤 Надувные лодки:\n\n"
                 "• Лодка ПВХ 'Рыбак-300' - 25 000 ₽\n"
                 "• Лодка ПВХ 'Турист-380' - 45 000 ₽\n"
                 "• Лодка ПВХ 'Охотник-420' - 65 000 ₽\n\n"
                 "Для заказа напишите /menu",
            reply_markup=get_main_menu()
        )

    elif query.data == 'boat_motor':
        await query.edit_message_text(
            text="⛵️ Моторные лодки:\n\n"
                 "• Катер 'Спутник-450' - 250 000 ₽\n"
                 "• Катер 'Волна-520' - 380 000 ₽\n"
                 "• Катер 'Шторм-600' - 520 000 ₽\n\n"
                 "Для заказа напишите /menu",
            reply_markup=get_main_menu()
        )

    elif query.data == 'boat_rowing':
        await query.edit_message_text(
            text="🛶 Гребные лодки:\n\n"
                 "• Лодка 'Тихое озеро' - 12 000 ₽\n"
                 "• Лодка 'Лесная' - 15 000 ₽\n"
                 "• Лодка 'Спортивная' - 22 000 ₽\n\n"
                 "Для заказа напишите /menu",
            reply_markup=get_main_menu()
        )

    elif query.data == 'price':
        try:
            with open('/content/прайс.xlsx', 'rb') as file:
                await query.message.reply_document(
                    document=file,
                    filename='прайс-лист.xlsx',
                    caption="📥 Ваш прайс-лист:"
                )
            await query.edit_message_text(
                text="✅ Файл с прайс-листом отправлен!",
                reply_markup=get_main_menu()
            )
        except FileNotFoundError:
            await query.edit_message_text(
                text="📥 Скачать прайс-лист можно по ссылке:\n"
                     "https://example.com/price-list.pdf\n\n"
                     "Или запросите у оператора.",
                reply_markup=get_main_menu()
            )

    elif query.data == 'about':
        await query.edit_message_text(
            text="ℹ️ О нас:\n\n"
                 "Мы работаем с 2010 года и предлагаем:\n"
                 "✅ Качественные лодки от производителя\n"
                 "✅ Гарантия на все товары\n"
                 "✅ Доставка по всей стране\n"
                 "✅ Профессиональная консультация\n\n"
                 "Наш адрес: г. Москва, ул. Лодочная, д. 1\n"
                 "Телефон: +7 (999) 123-45-67",
            reply_markup=get_main_menu()
        )

    elif query.data == 'back_to_menu':
        await query.edit_message_text(
            text="📋 Главное меню:",
            reply_markup=get_main_menu()
        )

# Обработчик текстовых сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает обычные текстовые сообщения"""
    text = update.message.text.lower()

    if any(word in text for word in ['привет', 'здравствуй', 'здравствуйте']):
        await update.message.reply_text(
            f"👋 Привет, {update.effective_user.first_name}! Чем могу помочь?",
            reply_markup=get_main_menu()
        )
    elif 'оператор' in text:
        await update.message.reply_text(
            "📞 Сейчас оператор свяжется с вами!",
            reply_markup=get_main_menu()
        )
    elif 'лодк' in text:
        await update.message.reply_text(
            "🚤 У нас большой выбор лодок. Откройте меню:",
            reply_markup=get_main_menu()
        )
    elif any(word in text for word in ['прайс', 'цена', 'стоимость']):
        await update.message.reply_text(
            "📥 Прайс-лист можно скачать через меню:",
            reply_markup=get_main_menu()
        )
    else:
        await update.message.reply_text(
            "Я вас не понял. Выберите действие из меню:",
            reply_markup=get_main_menu()
        )

async def run_bot():
    """Асинхронная функция запуска бота"""
    # Проверка токена
    if BOT_TOKEN == '8571456439:AAGawqrJaGiN7xaPEFDounsPnNQCgOxzWg4':
        print("=" * 60)
        print("⚠️  ВНИМАНИЕ: Используется тестовый токен!")
        print("=" * 60)
        print("Если бот не работает, получите свой токен у @BotFather")
        print("и замените его в переменной BOT_TOKEN")
        print("=" * 60)

    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()

    # Добавляем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("menu", menu))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Запускаем бота
    print("🚀 Бот запускается...")
    print("📱 Найдите своего бота в Telegram и напишите /start")
    print("⚠️ Для остановки выполните следующие действия:")
    print("   1. Нажмите на квадрат остановки (■) слева от ячейки")
    print("   2. Или нажмите Ctrl+M, затем I")
    print("=" * 60)

    # Используем initialize и start без run_polling
    await application.initialize()
    await application.start()

    # Запускаем polling
    await application.updater.start_polling()

    # Держим бота запущенным
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        # Останавливаем бота
        await application.updater.stop()
        await application.stop()
        await application.shutdown()

# Запуск бота в Colab
def main():
    """Главная функция запуска"""
    try:
        # Получаем или создаем event loop
        loop = asyncio.get_event_loop()

        # Запускаем бота
        loop.run_until_complete(run_bot())
    except KeyboardInterrupt:
        print("\n👋 Бот остановлен")
    except RuntimeError as e:
        if "already running" in str(e):
            print("⚠️ Event loop уже запущен. Используем существующий...")
            # Альтернативный способ запуска
            try:
                # Создаем задачу в существующем event loop
                asyncio.create_task(run_bot())
                print("✅ Бот запущен в фоновом режиме!")
                print("📱 Бот работает! Не закрывайте эту ячейку.")
                print("⚠️ Для остановки выполните:")
                print("   1. Нажмите на квадрат остановки (■) слева от ячейки")
                print("   2. Или перезапустите среду выполнения")
            except Exception as e2:
                print(f"❌ Ошибка запуска: {e2}")
        else:
            print(f"❌ Ошибка: {e}")

if __name__ == '__main__':
    main()