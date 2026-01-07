## Description

This application provides service to fetch weather data for provided city name.

### How it works?

1. Make api call to `http://127.0.0.1:8000/weather/{city_name}`


## Installation

### Install on local machine

1. Create python environment if you have existing one activate it or just install requirements on root level
2. Install the requirements: `pip install -r requirements.txt`
3. Start the development server: `uvicorn main:app --reload`

### Run application using container

If you don't want to install the requirements on a local machine, you
can use the container image:

1. Build the docker image: `docker build -f docker/Dockerfile -t weather_app_task .`
2. Run the container: `docker-compose -f docker/docker-compose.yaml up`