from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    url = "https://dragonball-api.com/api/characters/1"
    response = requests.get(url)
    print(response)
    html_content = "<h1>Hello this is a test<h1>"
    return html_content

if __name__ == "__main__": 
    app.run()
