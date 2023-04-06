FROM python:3.8-alpine

RUN apk update \
    && apk add gcc g++ python3-dev musl-dev build-essential
RUN pip install --upgrade pip

WORKDIR /app
COPY ./requirements_prod.txt requirements.txt
RUN pip3 install -r requirements.txt

COPY . .
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "HMC_elections.wsgi"]