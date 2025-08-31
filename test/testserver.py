import requests

url = "http://flask_app:5001/add"
data = {
    "title": "My First Todo"
}

response = requests.post(url, data=data)