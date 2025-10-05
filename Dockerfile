FROM python:3.11

ENV DockerHOME=/app/
RUN mkdir -p $DockerHOME
WORKDIR $DockerHOME

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Install netcat-openbsd for the wait-for-db loop
RUN apt-get update && apt-get install -y netcat-openbsd

RUN pip install --upgrade pip

COPY . $DockerHOME
RUN pip install -r requirements.txt
RUN chmod +x run_server.sh
