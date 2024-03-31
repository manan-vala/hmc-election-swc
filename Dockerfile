FROM python:3.8-alpine

RUN apk update \
    && apk add gcc g++ python3-dev musl-dev
RUN apk add libffi-dev
RUN pip install --upgrade pip

WORKDIR /app
COPY ./requirements_prod.txt requirements.txt
RUN pip3 install -r requirements.txt
RUN pip3 install gunicorn
COPY . .
CMD ["sh","scripts/migrate_and_run"]
# CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "15" ,"HMC_elections.wsgi"]
