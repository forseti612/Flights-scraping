
# webscraping prices from the skyscanner website 

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# skyscanner /from/to/rok,měsíc,den/

# skyscanner keeps giving CPATCHAS, using kayak instead for now
# /from-to/year/month/day/ 

url = "https://www.kayak.ie/flights/PRG-KUT/2024-08-06?sort=price_a"

""" response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser') """

# if java script needs to run we use selenium

# options to avoid CAPTCHA
options = Options()
# options.add_argument("--headless")
options.add_argument('--no-sandbox')
options.add_argument('--disable-gpu')
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument("--disable-extensions")
# Adding a common user agent
options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36')

# run the page with js
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.get(url)

time.sleep(60)

html_content = driver.page_source

# dealing with pop up



""" # persing

# print all the div classes
# Find all div elements
divs = soup.find_all('div')

# Print the class attribute of each div
for div in divs:
    # Check if 'class' attribute exists for the div
    if div.has_attr('class'):
        print(div['class'])
    else:
        print("This div has no class.")

# Find the div with class 'f8F1'
div_content = soup.find('div', class_='f8F1-price-text')

if div_content:
    print(div_content.text)
else:
    print("No div with the class was found.")
 """