FROM python:3.12

RUN mkdir -p /app/weather_app_task
WORKDIR /app

ADD requirements.txt requirements.txt

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

ADD . /app/weather_app_task

WORKDIR /app/weather_app_task/

