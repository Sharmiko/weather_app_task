import os
import json
from typing import Optional
from datetime import datetime

import aiohttp
from fastapi import HTTPException

from config import API_KEY, DATA_FILES, LOG_FILE
from weather.json_logger import JsonLogger
from weather.presentation.response_models import GetWeatherResponse


class GetWeatherUseCase:

    WEATHER_ENDPOINT = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self) -> None:
        self.logger = JsonLogger(LOG_FILE)

    def _save_response_to_file(self, city: str, response: dict) -> None:
        timestamp = datetime.utcnow().timestamp()
        file_path = f"{DATA_FILES}/{city}_{timestamp}.json"

        self.logger.emit({"timestamp": timestamp, "city": city, "file_path": file_path})

        with open(file_path, "w") as f:
            f.write(json.dumps(response))

    @staticmethod
    def _check_for_cached_data(city: str) -> Optional[str]:
        """Helper function that checks for cached data for provided city
        no older than 5m, if such file exists file name is returned
        otherwise nonetype
        """

        files = [file for file in os.listdir(DATA_FILES) if city in file]
        current_timestamp = datetime.utcnow().timestamp()

        most_recent_timestamp = 0
        for file in files:
            raw_timestamp = float(file.lstrip(f"{city}_").rstrip(".json"))
            difference = current_timestamp - raw_timestamp
            if difference <= 5 * 60 and raw_timestamp > most_recent_timestamp:
                most_recent_timestamp = raw_timestamp

        if most_recent_timestamp:
            return f"{DATA_FILES}/{city}_{most_recent_timestamp}.json"

        return None

    @staticmethod
    def _load_cached_data(file_path: str) -> dict:
        with open(file_path, "r") as f:
            return json.loads(f.read())

    async def execute(self, city: str) -> GetWeatherResponse:

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        cached_data_file = self._check_for_cached_data(city)
        if cached_data_file:
            data = self._load_cached_data(cached_data_file)
            return GetWeatherResponse(
                weather_main=data["weather"][0]["main"],
                weather_description=data["weather"][0]["description"],
                temperature=data["main"]["temp"],
                humidity=data["main"]["humidity"],
                wind_speed=data["wind"]["speed"],
                wind_degree=data["wind"]["deg"]
            )

        async with aiohttp.ClientSession() as session:
            async with session.get(self.WEATHER_ENDPOINT, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    self._save_response_to_file(city, data)
                    return GetWeatherResponse(
                        weather_main=data["weather"][0]["main"],
                        weather_description=data["weather"][0]["description"],
                        temperature=data["main"]["temp"],
                        humidity=data["main"]["humidity"],
                        wind_speed=data["wind"]["speed"],
                        wind_degree=data["wind"]["deg"]
                    )
                else:
                    errors = await response.json()
                    raise HTTPException(status_code=int(errors["cod"]), detail=errors["message"])
