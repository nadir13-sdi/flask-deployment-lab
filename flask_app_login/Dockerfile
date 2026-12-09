FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY flask_app_login/ .
EXPOSE 5555
CMD ["python", "flask_app_login.py"]
