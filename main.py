import requests
from tkinter import Tk, simpledialog, messagebox

API_KEY = "523ebcdd8c65f372243e39c1815855a6"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        messagebox.showerror("Error", f"City not found!\n{data.get('message')}")
        return

    result = (
        f"Weather in {data['name']}, {data['sys']['country']}\n\n"
        f"Temperature: {data['main']['temp']}°C\n"
        f"Feels like: {data['main']['feels_like']}°C\n"
        f"Condition: {data['weather'][0]['description']}\n"
        f"Humidity: {data['main']['humidity']}%\n"
        f"Wind Speed: {data['wind']['speed']} m/s"
    )
    messagebox.showinfo("Weather Report", result)

# Setup hidden root window
root = Tk()
root.withdraw()

while True:
    city = simpledialog.askstring("Weather App", "Enter city name (Cancel to exit):")
    if city is None:  # user clicked Cancel
        break
    get_weather(city)