TAX_RATE = 0.20

def register_client(name, phone):
    return {
        "имя": name,
        "телефон": phone,
        "статус": "активен"
    }

def create_order(item, price, loyalty_card=False):
    if loyalty_card:
        final_price = price * 0.9
        print(f"Заказ {item} оформлен со скидкой. К оплате: {final_price:.2f}")
    else:
        print(f"Заказ {item} оформлен. К оплате: {price:.2f}")

def calculate_tax(price):
    print(f"Глобальная TAX_RATE до изменений: {TAX_RATE}")
    
    TAX_RATE = 0.15
    print(f"Локальная TAX_RATE внутри функции: {TAX_RATE}")
    
    tax_amount = price * 0.15
    print(f"Сумма налога: {tax_amount:.2f}")
    return tax_amount

if __name__ == "__main__":
    client1 = register_client("Иван Петров", "+7-999-123-4567")
    print(f"Зарегистрирован клиент: {client1}")
    
    create_order("Ноутбук", 50000)
    create_order("Телефон", 30000, loyalty_card=True)
    
    print(f"\nГлобальная TAX_RATE до вызова: {TAX_RATE}")
    calculate_tax(1000)
    print(f"Глобальная TAX_RATE после вызова: {TAX_RATE}")
