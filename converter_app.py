# converter_app.py
import tkinter as tk
from tkinter import ttk, messagebox
from currency_parser import fetch_currency_rates


class CurrencyConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Конвертер валют ЦБ РФ")
        self.root.geometry("400x300")

        # Загружаем курсы валют
        self.rates = fetch_currency_rates()
        if not self.rates:
            messagebox.showerror("Ошибка", "Не удалось загрузить курсы валют с сайта ЦБ РФ.")
            root.after(100, root.destroy)
            return

        self.currencies = sorted(self.rates.keys())

        # Элементы интерфейса
        ttk.Label(root, text="Из валюты:").pack(pady=5)
        self.from_currency = ttk.Combobox(root, values=self.currencies, state='readonly')
        self.from_currency.set("USD")
        self.from_currency.pack()

        ttk.Label(root, text="В валюту:").pack(pady=5)
        self.to_currency = ttk.Combobox(root, values=self.currencies, state='readonly')
        self.to_currency.set("RUB")
        self.to_currency.pack()

        ttk.Label(root, text="Сумма:").pack(pady=5)
        self.amount_entry = ttk.Entry(root)
        self.amount_entry.pack()

        ttk.Button(root, text="Конвертировать", command=self.convert).pack(pady=10)

        self.result_label = ttk.Label(root, text="", font=("Arial", 12))
        self.result_label.pack(pady=10)

    def convert(self):
        """Обработка нажатия кнопки 'Конвертировать'."""
        try:
            amount = float(self.amount_entry.get().replace(',', '.'))
        except ValueError:
            messagebox.showwarning("Ошибка ввода", "Введите корректное число.")
            return

        from_cur = self.from_currency.get()
        to_cur = self.to_currency.get()

        if from_cur not in self.rates or to_cur not in self.rates:
            messagebox.showerror("Ошибка", "Выбрана недопустимая валюта.")
            return

        result = amount * self.rates[from_cur] / self.rates[to_cur]
        self.result_label.config(
            text=f"{amount:.2f} {from_cur} = {result:.2f} {to_cur}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyConverterApp(root)
    root.mainloop()
