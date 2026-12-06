FROM python:3.12-slim
WORKDIR /record
COPY . /record
RUN python3 -I ksr83/verify_ksr83_offline.py /record/ksr83
