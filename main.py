import json
from src.views import main_page, events_page
from src.services import main_search, main_phone_search, top_cashback_categories
from src.reports import spending_by_category
from src.utils import load_transactions_from_excel


def demo():
    print("\n" + "=" * 60)
    print("КУРСОВАЯ РАБОТА: Банковский аналитик")
    print("=" * 60)

    # ==================== 1. ГЛАВНАЯ СТРАНИЦА ====================
    print("\n1. ГЛАВНАЯ СТРАНИЦА")
    result = main_page("2025-06-07 15:30:00")
    data = json.loads(result)

    print(f"   Приветствие: {data['greeting']}")

    # Карты (информация о каждой карте)
    print(f"   Карт: {len(data['cards'])}")
    for card in data['cards']:
        print(f"      - Карта **{card['last_digits']}: потрачено {card['total_spent']:.2f} руб., кешбэк {card['cashback']:.2f} руб.")

    # Топ-5 транзакций
    print(f"   Топ-5 транзакций:")
    for i, t in enumerate(data['top_transactions'], 1):
        print(f"      {i}. {t['date']} | {t['amount']:.2f} руб. | {t['category']} | {t['description'][:50]}...")

    # Курсы валют
    print(f"   Курсы валют:")
    for cr in data['currency_rates']:
        print(f"      {cr['currency']}: {cr['rate']:.2f} руб.")

    # Акции
    print(f"   Акции:")
    for sp in data['stock_prices']:
        print(f"      {sp['stock']}: ${sp['price']:.2f}" if sp['price'] else f"      {sp['stock']}: нет данных")

    # ==================== 2. СТРАНИЦА СОБЫТИЯ ====================
    print("\n2. СТРАНИЦА СОБЫТИЯ (декабрь 2021)")
    result = events_page("2021-12-31", "M")
    data = json.loads(result)

    print(f"   Расходы: {data['expenses']['total_amount']} руб.")
    print(f"   Доходы: {data['income']['total_amount']} руб.")

    print("   Топ-7 категорий расходов:")
    for cat in data['expenses']['main'][:7]:
        print(f"      - {cat['category']}: {cat['amount']} руб.")
    if len(data['expenses']['main']) > 7:
        print(f"      - Остальное: {data['expenses']['main'][-1]['amount']} руб.")

    print("   Переводы и наличные:")
    for cat in data['expenses']['transfers_and_cash']:
        print(f"      - {cat['category']}: {cat['amount']} руб.")

    print("   Топ категорий доходов:")
    for cat in data['income']['main'][:5]:
        print(f"      - {cat['category']}: {cat['amount']} руб.")

    # ==================== 3. ПОИСК ПО СЛОВУ ====================
    print("\n3. ПОИСК ПО СЛОВУ 'перевод'")
    result = main_search("перевод")
    data = json.loads(result)
    print(f"   Найдено транзакций: {len(data)}")
    for i, t in enumerate(data[:3], 1):
        desc = t.get("Описание", "")[:60]
        print(f"      {i}. {desc}...")

    # ==================== 4. ПОИСК ПО ТЕЛЕФОНАМ ====================
    print("\n4. ПОИСК ПО ТЕЛЕФОНАМ")
    result = main_phone_search()
    data = json.loads(result)
    print(f"   Найдено транзакций с телефонами: {len(data)}")
    for i, t in enumerate(data[:3], 1):
        desc = t.get("Описание", "")[:60]
        print(f"      {i}. {desc}...")

    # ==================== 5. ТОП-3 КАТЕГОРИИ КЕШБЭКА ====================
    print("\n5. ТОП-3 КАТЕГОРИИ КЕШБЭКА")
    transactions = load_transactions_from_excel('data/operations.xlsx')
    result = top_cashback_categories(transactions)
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # ==================== 6. ТРАТЫ ПО КАТЕГОРИИ ====================
    print("\n6. ТРАТЫ ПО КАТЕГОРИИ 'Супермаркеты' (3 месяца)")
    result = spending_by_category("Супермаркеты", "2022-01-15")
    print(f"   Найдено транзакций: {len(result)}")
    if result:
        print(f"   Пример: {result[0].get('Описание', 'Нет описания')[:60]}...")

    print("\n✅ Демонстрация завершена\n")


if __name__ == "__main__":
    demo()
