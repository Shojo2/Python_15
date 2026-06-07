import tkinter as tk
from tkinter import ttk, messagebox
import random

class HistoricalFactsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Исторические факты")
        self.root.geometry("600x500")
        self.root.configure(bg="#f5e6d3")
        
        self.facts_db = {
            "476": "Падение Западной Римской империи",
            "800": "Коронация Карла Великого",
            "862": "Призвание варягов на Русь",
            "988": "Крещение Руси князем Владимиром",
            "1096": "Начало Первого крестового похода",
            "1212": "Ледовое побоище (по некоторым данным)",
            "1242": "Ледовое побоище - разгром тевтонцев",
            "1380": "Куликовская битва",
            "1453": "Падение Константинополя",
            "1480": "Стояние на Угре - конец монгольского ига",
            "1492": "Открытие Америки Колумбом",
            "1547": "Венчание Ивана Грозного на царство",
            "1613": "Начало династии Романовых",
            "1703": "Основание Санкт-Петербурга",
            "1776": "Декларация независимости США",
            "1789": "Начало Великой французской революции",
            "1812": "Отечественная война с Наполеоном",
            "1861": "Отмена крепостного права в России",
            "1914": "Начало Первой мировой войны",
            "1917": "Октябрьская революция",
            "1941": "Начало Великой Отечественной войны",
            "1945": "Окончание Второй мировой войны",
            "1961": "Первый полёт человека в космос (Юрий Гагарин)",
            "1969": "Высадка человека на Луну",
            "1991": "Распад СССР",
        }
        
        self.create_widgets()
    
    def create_widgets(self):
        title = tk.Label(self.root, text="Исторические факты", 
                        font=("Arial", 18, "bold"), bg="#f5e6d3", fg="#8B4513")
        title.pack(pady=20)
        
        frame = tk.LabelFrame(self.root, text="Выберите год", 
                             font=("Arial", 11), bg="#f5e6d3", padx=10, pady=10)
        frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(frame, text="Год:", font=("Arial", 11), bg="#f5e6d3").grid(row=0, column=0, padx=5)
        self.year_entry = tk.Entry(frame, font=("Arial", 11), width=15)
        self.year_entry.grid(row=0, column=1, padx=5)
        self.year_entry.bind("<Return>", lambda event: self.get_fact_by_year())
        
        tk.Button(frame, text="Найти факт", command=self.get_fact_by_year,
                 bg="#8B4513", fg="white", font=("Arial", 10), padx=10).grid(row=0, column=2, padx=5)
        
        tk.Button(frame, text="Случайный факт", command=self.get_random_fact,
                 bg="#D2691E", fg="white", font=("Arial", 10), padx=10).grid(row=0, column=3, padx=5)
        
        years_list = "Доступные годы: 476, 800, 862, 988, 1242, 1380, 1492, 1613, 1703, 1812, 1861, 1917, 1945, 1961, 1991"
        years_label = tk.Label(frame, text=years_list, font=("Arial", 8), bg="#f5e6d3", fg="gray")
        years_label.grid(row=1, column=0, columnspan=4, pady=5)
        
        result_frame = tk.LabelFrame(self.root, text="Исторический факт", 
                                    font=("Arial", 12, "bold"), bg="white", padx=15, pady=15)
        result_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.fact_text = tk.Text(result_frame, font=("Arial", 12), wrap="word", height=12)
        self.fact_text.pack(fill="both", expand=True)
        
        self.status_label = tk.Label(self.root, text="Готов к работе", 
                                    font=("Arial", 9), bg="#f5e6d3", fg="gray")
        self.status_label.pack(side="bottom", pady=10)
    
    def get_fact_by_year(self):
        year_str = self.year_entry.get().strip()
        if not year_str:
            messagebox.showwarning("Ошибка", "Введите год!")
            return
        
        try:
            year = int(year_str)
        except ValueError:
            messagebox.showwarning("Ошибка", "Введите число (год)!")
            return
        
        if str(year) in self.facts_db:
            fact = f"В {year} году: {self.facts_db[str(year)]}"
        else:
            years = [int(y) for y in self.facts_db.keys()]
            closest = min(years, key=lambda y: abs(y - year))
            fact = f"Точных данных о {year} годе нет. Ближайший известный год: {closest} - {self.facts_db[str(closest)]}"
        
        self.fact_text.delete(1.0, tk.END)
        self.fact_text.insert(1.0, fact)
        self.status_label.config(text=f"Факт о {year} годе", fg="green")
    
    def get_random_fact(self):
        self.year_entry.delete(0, tk.END)
        year = random.choice(list(self.facts_db.keys()))
        fact = f"В {year} году: {self.facts_db[year]}"
        
        self.fact_text.delete(1.0, tk.END)
        self.fact_text.insert(1.0, fact)
        self.status_label.config(text="Случайный исторический факт", fg="green")

if __name__ == "__main__":
    root = tk.Tk()
    app = HistoricalFactsApp(root)
    root.mainloop()
