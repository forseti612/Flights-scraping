
# webscraping prices from the skyscanner website

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait as wait
from selenium.webdriver.support import expected_conditions as EC

def scrape_flight_prices(URL):

    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Runs Chrome in headless mode.
    chrome_options.add_argument('--no-sandbox')  # Bypass OS security model
    chrome_options.add_argument('--disable-gpu')  # applicable to windows os only
    chrome_options.add_argument('start-maximized')  # 
    chrome_options.add_argument('disable-infobars')
    chrome_options.add_argument("--disable-extensions")

    # Set path to chromedriver as per your configuration
    webdriver_service = webdriver.chrome.service.Service(executable_path='chromedriver.exe')

    # Choose the appropriate version based on your browser
    browser = webdriver.Chrome(service=webdriver_service, options=chrome_options)

    # PARSE THE HTML
    browser.get(URL)
    soup = BeautifulSoup(browser.page_source, "lxml")
    price = soup.findAll("div", attrs={'class':'Price_mainPriceContainer__MDM3O'}) 

    prices = [price.text for price in wait(browser, 20).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "Price_mainPriceContainer__MDM3O")))]
    print(prices)

URL1="https://www.skyscanner.cz/transport/flights/prg/kut/240802/?adultsv2=1&cabinclass=economy&childrenv2=&inboundaltsenabled=false&outboundaltsenabled=false&ref=home&rtn=0&stops=!twoPlusStops"
scrape_flight_prices(URL1)


