FROM ubuntu:latest

WORKDIR /app

COPY . .

RUN apt-get update && \
    apt-get install -y python3 python3-pip python3-venv

RUN python3 -m venv /opt/venv

RUN /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

ENTRYPOINT ["/opt/venv/bin/python"]

CMD ["manage.py", "runserver", "0.0.0.0:8000"]



##########################

Python and pip are already installed.  no need to intall pip 

# FROM python:3.12-slim

# WORKDIR /app

# COPY . .

# RUN pip install --no-cache-dir -r requirements.txt

# EXPOSE 8000

# CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]