import json

from src.services import (main_phone_search, main_search,
                          top_cashback_categories)
from src.utils import load_transactions_from_excel
from src.views import events_page, main_page


def demo():
    print("\n" + "=" * 60)
    print("КУРСОВАЯ РАБОТА: Банковский аналитик")
    print("=" * 60)

    # 1. Главная страница
    print("\n1. ГЛАВНАЯ СТРАНИЦА")
    result = main_page("2025-06-07 15:30:00")
    data = json.loads(result)
    print(f"   Приветствие: {data['greeting']}")
    print(f"   Карт: {len(data['cards'])}")
    print(f"   Топ-5 транзакций: {len(data['top_transactions'])}")
    print(f"   Курсы валют: {len(data['currency_rates'])}")
    print(f"   Акции: {len(data['stock_prices'])}")

    # 2. События
    print("\n2. СТРАНИЦА СОБЫТИЯ (декабрь 2021)")
    result = events_page("2021-12-31", "M")
    data = json.loads(result)
    print(f"   Расходы: {data['expenses']['total_amount']} руб.")
    print(f"   Доходы: {data['income']['total_amount']} руб.")
    print(f"   Топ категорий: {len(data['expenses']['main'])}")

    # 3. Поиск
    print("\n3. ПОИСК ПО СЛОВУ 'перевод'")
    result = main_search("перевод")
    data = json.loads(result)
    print(f"   Найдено транзакций: {len(data)}")

    # 4. Поиск телефонов
    print("\n4. ПОИСК ПО ТЕЛЕФОНАМ")
    result = main_phone_search()
    data = json.loads(result)
    print(f"   Найдено транзакций с телефонами: {len(data)}")

    # 5. Топ-3 кешбэка
    print("\n5. ТОП-3 КАТЕГОРИИ КЕШБЭКА")
    transactions = load_transactions_from_excel('data/operations.xlsx')
    result = top_cashback_categories(transactions)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    print("\n✅ Демонстрация завершена\n")


if __name__ == "__main__":
    demo()
