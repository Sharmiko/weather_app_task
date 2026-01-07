from pydantic import BaseModel


class GetWeatherResponse(BaseModel):
    weather_main: str
    weather_description: str
    temperature: float
    humidity: float
    wind_speed: float
    wind_degree: int
