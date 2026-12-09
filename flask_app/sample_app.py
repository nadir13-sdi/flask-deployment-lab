from datetime import datetime
from flask import Flask, request

sample = Flask(__name__)


@sample.route("/")
def main():
    now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return f"""
    <html>
    <head><title>App 1</title></head>
    <body style="background-color: #b5c7e3; font-family: 'Times New Roman', serif; padding: 10px;">
        <h1>App 1 - Client IP: {request.remote_addr}</h1>
        <h2>Heure actuelle : {now}</h2>
    </body>
    </html>
    """


if __name__ == "__main__":
    sample.run(host="0.0.0.0", port=5050)
