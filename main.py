# Глобальная переменная
TAX_RATE = 0.20  # НДС 20%


def register_client(name, phone):
    """Регистрация нового клиента"""
    return {
        "имя": name,
        "телефон": phone,
        "статус": "активен"
    }


def create_order(item, price, loyalty_card=False):
    """Создание заказа с учетом карты лояльности"""
    if loyalty_card:
        final_price = price * 0.9  # Скидка 10%
        print(f"Заказ {item} оформлен со скидкой. К оплате: {final_price:.2f}")
    else:
        print(f"Заказ {item} оформлен. К оплате: {price:.2f}")


def calculate_tax(price):
    """Расчет налога для товара"""
    print(f"Глобальная TAX_RATE до изменений: {TAX_RATE}")

    # Попытка перезаписать глобальную переменную
    TAX_RATE = 0.15
    print(f"Локальная TAX_RATE внутри функции: {TAX_RATE}")

    tax_amount = price * 0.15  # Используем локальное значение
    print(f"Сумма налога: {tax_amount:.2f}")
    return tax_amount


# Тестирование
if __name__ == "__main__":
    # Тестируем регистрацию
    client1 = register_client("Иван Петров", "+7-999-123-4567")
    print(f"Зарегистрирован клиент: {client1}")

    # Тестируем заказы
    create_order("Ноутбук", 50000)
    create_order("Телефон", 30000, loyalty_card=True)

    # Тестируем налоги
    print(f"\nГлобальная TAX_RATE до вызова: {TAX_RATE}")
    calculate_tax(1000)
    print(f"Глобальная TAX_RATE после вызова: {TAX_RATE}")  # Останется 0.20