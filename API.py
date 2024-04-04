
# RapidAPI unoficial API (uses scraping)

import requests

url = "https://skyscanner80.p.rapidapi.com/api/v1/flights/search-one-way"

querystring = {"fromId":"eyJzIjoiTEFYQSIsImUiOiIyNzUzNjIxMSIsImgiOiIyNzUzNjIxMSJ9=","toId":"eyJzIjoiTE9ORCIsImUiOiIyNzU0NDAwOCIsImgiOiIyNzU0NDAwOCJ9","departDate":"2024-06-01","adults":"1","currency":"USD","market":"US","locale":"en-US"}

headers = {
	"X-RapidAPI-Key": "851e6ad1a8msh38a4b74de1623cap16125fjsn9330ae7d0e27",
	"X-RapidAPI-Host": "skyscanner80.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)

print(response.json())
