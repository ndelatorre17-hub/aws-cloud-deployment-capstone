
from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AWS Cloud Deployment Capstone</title>
    </head>
    <body>
        <h1>AWS Cloud Deployment Capstone</h1>
        <p>Successfully deployed using AWS.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=8000)
