import os

import requests
from nicegui import ui

API_URL = os.environ["API_URL"]

CITIES = {
    "Istanbul": {"latitude": 41.01, "longitude": 28.98},
    "London": {"latitude": 51.51, "longitude": -0.13},
    "New York": {"latitude": 40.71, "longitude": -74.01},
}


@ui.page("/")
def home():
    ui.label("Docker workshop").classes("text-2xl")

    with ui.card():
        ui.label("Calculator").classes("text-lg")
        a = ui.number("a", value=6)
        b = ui.number("b", value=7)
        operation = ui.select(["add", "subtract", "multiply"], value="multiply")

        def calculate():
            params = {"a": a.value, "b": b.value, "operation": operation.value}
            answer = requests.get(f"{API_URL}/calculate", params=params).json()
            result.set_text(f"Result: {answer['result']}")

        ui.button("Calculate", on_click=calculate)
        result = ui.label("Result: -")

    with ui.card():
        ui.label("Weather").classes("text-lg")
        city = ui.select(list(CITIES), value="Istanbul")

        def get_weather():
            answer = requests.get(f"{API_URL}/weather", params=CITIES[city.value]).json()
            weather.set_text(f"{answer['temperature_2m']} °C, wind {answer['wind_speed_10m']} km/h")

        ui.button("Get weather", on_click=get_weather)
        weather = ui.label("-")


ui.run(host="0.0.0.0", port=8080, title="Docker workshop", show=False, reload=False)
