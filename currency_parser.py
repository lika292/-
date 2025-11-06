# currency_parser.py
import requests
from bs4 import BeautifulSoup
from datetime import date
import csv


def fetch_currency_rates():
    """Загружает курсы валют с сайта ЦБ РФ, сохраняет их в CSV и возвращает словарь курсов."""
    url = "https://cbr.ru/currency_base/daily/"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print("Ошибка при загрузке сайта!", e)
        return None

    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find('table', class_='data')
    if not table:
        print("Не удалось найти таблицу курсов на странице ЦБ.")
        return None

    rows = table.find_all('tr')[1:]  # пропускаем заголовок таблицы

    rates = {"RUB": 1.0}  # добавляем рубль как базовую валюту

    filename = f"currency_rates_{date.today()}.csv"
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Цифровой код', 'Буквенный код', 'Единиц', 'Валюта', 'Курс'])

        for row in rows:
            cols = [col.text.strip() for col in row.find_all('td')]
            writer.writerow(cols)

            code = cols[1]
            nominal = float(cols[2].replace(',', '.'))
            rate = float(cols[4].replace(',', '.'))
            rates[code] = rate / nominal  # курс за 1 единицу валюты

    return rates
