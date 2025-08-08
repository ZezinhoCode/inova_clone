FROM python:3.9

RUN mkdir /inova

WORKDIR /inova

ADD . /inova/

ENV PYTHONDONTWRITEBYDECODE 1
ENV PYTHONBUFFERED 1

RUN pip install --upgrade pip
COPY ./requirements.txt .
RUN pip install -r requirements.txt

COPY . .