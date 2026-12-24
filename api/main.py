import requests
from fastapi import FastAPI

app = FastAPI(title="Workshop API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/calculate")
def calculate(a: float, b: float, operation: str):
    results = {"add": a + b, "subtract": a - b, "multiply": a * b}
    return {"result": results[operation]}


@app.get("/weather")
def weather(latitude: float, longitude: float):
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m",
        },
    )
    return response.json()["current"]
