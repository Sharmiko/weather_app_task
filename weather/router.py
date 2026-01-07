from fastapi import APIRouter
from weather.domain.get_weather import GetWeatherUseCase
from weather.presentation.response_models import GetWeatherResponse

router = APIRouter(prefix="/weather")


@router.get("/{city:str}", response_model=GetWeatherResponse)
async def get_weather_by_city(city: str) -> GetWeatherResponse:
    use_case = GetWeatherUseCase()
    return await use_case.execute(city)
