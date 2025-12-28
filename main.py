import requests
import datetime as dt
import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = "matrixchagz"
TOKEN = os.environ.get("TOKEN")

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": "graph69",
    "name": "Steps Graph",
    "unit": "Steps",
    "type": "int",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN": TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph69"

quantity = input("How many steps did you walk today? ")
today = dt.datetime(year=2025, month=12, day=25)

pixel_config = {
    "date": today.strftime("%Y%m%d"),
    "quantity": quantity
}

response = requests.post(url=pixel_endpoint, json=pixel_config, headers=headers)
print(response.text)

update_pixel_endpoint = f"{pixel_endpoint}/{today.strftime("%Y%m%d")}" 

update_pixel_config = {
    "quantity": quantity
}

# response = requests.put(url=update_pixel_endpoint, json=update_pixel_config, headers=headers)
# print(response.text)

response = requests.delete(url=update_pixel_endpoint, headers=headers)
print(response.text)