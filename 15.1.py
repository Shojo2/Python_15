import tkinter as tk
from tkinter import ttk, messagebox
import random
from datetime import datetime

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погодное приложение")
        self.root.geometry("500x550")
        self.root.configure(bg="#f0f0f0")
        
        self.create_widgets()
    
    def create_widgets(self):
        title = tk.Label(self.root, text="Погодное приложение", 
                        font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
        title.pack(pady=20)
        
        frame = tk.Frame(self.root, bg="#f0f0f0")
        frame.pack(pady=20)
        
        tk.Label(frame, text="Город:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=5)
        self.city_entry = tk.Entry(frame, font=("Arial", 12), width=25)
        self.city_entry.grid(row=0, column=1, padx=5)
        self.city_entry.bind("<Return>", lambda event: self.get_weather())
        
        tk.Button(frame, text="Получить погоду", command=self.get_weather,
                 bg="#4CAF50", fg="white", font=("Arial", 10), padx=15).grid(row=0, column=2, padx=10)
        
        self.result_frame = tk.LabelFrame(self.root, text="Информация о погоде", 
                                         font=("Arial", 12, "bold"), bg="white", padx=15, pady=15)
        self.result_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.text_result = tk.Text(self.result_frame, font=("Arial", 11), height=12, width=45, wrap="word")
        self.text_result.pack()
    
    def get_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Ошибка", "Введите название города!")
            return
        
        weather_data = {
            "москва": {"temp": 15, "condition": "облачно", "humidity": 65, "wind": 5},
            "санкт-петербург": {"temp": 12, "condition": "дождь", "humidity": 80, "wind": 7},
            "сочи": {"temp": 25, "condition": "солнечно", "humidity": 55, "wind": 3},
            "новосибирск": {"temp": 5, "condition": "снег", "humidity": 70, "wind": 4},
            "екатеринбург": {"temp": 8, "condition": "облачно", "humidity": 68, "wind": 6},
            "казань": {"temp": 10, "condition": "дождь", "humidity": 75, "wind": 5},
            "нижний новгород": {"temp": 11, "condition": "облачно", "humidity": 72, "wind": 4},
            "ростов-на-дону": {"temp": 18, "condition": "солнечно", "humidity": 60, "wind": 5},
        }
        
        city_lower = city.lower()
        if city_lower in weather_data:
            data = weather_data[city_lower]
            temp = data["temp"]
            feels = temp - 2 if data["condition"] == "дождь" else temp + 1
            condition = data["condition"]
            humidity = data["humidity"]
            wind = data["wind"]
            pressure = 1013
        else:
            temps = [-10, -5, 0, 5, 10, 15, 20, 25, 30]
            conditions = ["ясно", "облачно", "дождь", "снег", "туман", "гроза"]
            temp = random.choice(temps)
            condition = random.choice(conditions)
            humidity = random.randint(30, 90)
            wind = random.randint(0, 15)
            pressure = random.randint(980, 1030)
            feels = temp + random.randint(-3, 3)
        
        now = datetime.now().strftime("%d.%m.%Y %H:%M")
        
        weather_text = f"""
Дата: {now}

Город: {city.title()}
Температура: {temp} C
Ощущается как: {feels} C
Влажность: {humidity}%
Давление: {pressure} гПа
Ветер: {wind} м/с
Погода: {condition.capitalize()}
"""
        self.text_result.delete(1.0, tk.END)
        self.text_result.insert(1.0, weather_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
