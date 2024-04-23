
# webscraping prices from the kayak website 

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import re
from urllib.parse import urlparse, urlunparse
from datetime import datetime, timedelta
import random

# url format /from-to/year/month/day/
url_template = "https://www.kayak.ie/flights/PRG-KUT/2024-08-06?sort=price_a"

# options for selenium to hopefuly avoid CAPTCHA
options = Options()
options.add_argument('--no-sandbox')
options.add_argument('--disable-gpu')
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument("--disable-extensions")
# options.add_argument("--headless")

# rotating user agents
user_agents = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36",
    "Mozilla/5.0 (iPhone14,3; U; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/602.1.50 (KHTML, like Gecko) Version/10.0 Mobile/19A346 Safari/602.1",
]

# function to get all dates within two dates
def get_all_dates(date_start, date_end, year):

    # Convert month-day to full date
    start_date = datetime.strptime(f"{year}-{date_start}", "%Y-%m-%d")
    end_date = datetime.strptime(f"{year}-{date_end}", "%Y-%m-%d")
    
    # Generate dates
    current_date = start_date
    while current_date <= end_date:
        yield current_date.strftime("%Y-%m-%d")
        current_date += timedelta(days=1)

### function to get prices
def get_prices(airport_from, airport_to, date_start, date_end, year):

    # airport_to and aiport_from are airport codes per kayak website
    # dat_start and date_end need to be in the following format with one leading zero if needed: month-day (e.g. 08-12)
    # year is selfexplentory

    # parsing the urls

    # initiate list of all urls to be checked
    urls = []

    # Generate all dates between start and end dates
    for date in get_all_dates(date_start, date_end, year):
        
        parsed_url_template = urlparse(url_template)
        path_parts = parsed_url_template.path.split('/')

        # Here we can change the airports and date
        path_parts[2] = f"{airport_from}-{airport_to}"
        path_parts[3] = f"{date}"

        new_path = '/'.join(path_parts)

        url = urlunparse((parsed_url_template.scheme, parsed_url_template.netloc, new_path, parsed_url_template.params, parsed_url_template.query, parsed_url_template.fragment))

        urls.append(url)

    for url in urls:

        # run chrome with selenium

        # get an agent by random
        options.add_argument(f"--user-agent={random.choice(user_agents)}")

        driver = webdriver.Chrome(options=options)
        driver.get(url)

        # ger rid of pop up window
        time.sleep(2)

        button = driver.find_element(By.CSS_SELECTOR, ".RxNS.RxNS-mod-stretch.RxNS-mod-variant-outline.RxNS-mod-theme-base.RxNS-mod-shape-default.RxNS-mod-spacing-base.RxNS-mod-size-small")
        button.click()

        # get the html code
        time.sleep(5) # wait for the prices to load

        html_content = driver.page_source

        driver.quit()

        # persing the raw html
        soup = BeautifulSoup(html_content, 'html5lib')

        # class with price = "f8F1-price-text"
        div_content = soup.find_all('div', class_='f8F1-price-text')

        # find the lowest prices
        prices = []

        for div in div_content:
            price = div.text.strip()
            price_numeric = re.sub(r'[^\d.]+', '', price)
            prices.append(price_numeric)

        try:
            print(min(prices))
        except:
            print("None found")


if __name__ == "__main__":
    get_prices("PRG", "KUT", "08-01", "08-02", "2024")


# To do list:
# chrome keeps running in the background even after driver.quit()
# after some I keep getting CAPTCHA, probably need to randomize my ip or some shit? Or randomize the chrome agent options? Do some research or CAPTCHA solver maybe?
# always include links to the website and probably top 3 options, also time it takes to get there and number of changes, is overnight? etc...
# get prices in czk instead of EUR with actual dynamic rates
# probably create an UI (desktop, web AP?) for the future

