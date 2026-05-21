import tkinter as tk
from tkinter import ttk

class CurrencyConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Конвертер валют")
        self.geometry("550x400")
        self.currencies = ['USD', 'EUR', 'RUB', 'GBP', 'JPY']

        # Валюта "из"
        tk.Label(self, text="Из:").pack()
        self.from_currency = ttk.Combobox(self, values=self.currencies, state="readonly")
        self.from_currency.current(0)
        self.from_currency.pack()

        # Валюта "в"
        tk.Label(self, text="В:").pack()
        self.to_currency = ttk.Combobox(self, values=self.currencies, state="readonly")
        self.to_currency.current(1)
        self.to_currency.pack()

        # Сумма
        tk.Label(self, text="Сумма:").pack()
        self.amount_entry = tk.Entry(self)
        self.amount_entry.pack()

        # Кнопка
        tk.Button(self, text="Конвертировать", command=self.convert).pack(pady=10)

        # Таблица истории
        self.tree = ttk.Treeview(self, columns=('from', 'to', 'amount', 'result'), show='headings')
        for col, name in zip(('from', 'to', 'amount', 'result'), ('Из', 'В', 'Сумма', 'Результат')):
            self.tree.heading(col, text=name)
        self.tree.pack(fill='both', expand=True)
    
    def convert(self):
        pass  # Здесь пропишем логику позже

if __name__ == "__main__":
    app = CurrencyConverterApp()
    app.mainloop()
