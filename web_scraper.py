
# module to webscrape prices from the kayak website 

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
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:110.0) Gecko/20100101 Firefox/110.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36 Edg/111.0.0.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Safari/605.1.15"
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

    all_dates = list(get_all_dates(date_start, date_end, year))

    # Generate all dates between start and end dates
    for date in all_dates:
        
        parsed_url_template = urlparse(url_template)
        path_parts = parsed_url_template.path.split('/')

        # Here we can change the airports and date
        path_parts[2] = f"{airport_from}-{airport_to}"
        path_parts[3] = f"{date}"

        new_path = '/'.join(path_parts)

        url = urlunparse((parsed_url_template.scheme, parsed_url_template.netloc, new_path, parsed_url_template.params, parsed_url_template.query, parsed_url_template.fragment))

        urls.append(url)

    best_prices = []

    for index, url in enumerate(urls, start=1):

        print(f"Processing URL {index}: {url}") 
        # run chrome with selenium

        # get an agent by random
        options.add_argument(f"--user-agent={random.choice(user_agents)}")

        html_content = None  # Initialize html-content

        # driver with context manager (driver kept running in the background even after driver.quit() -- still happening sometimes!!!)
        with webdriver.Chrome(options=options) as driver:

            driver.get(url)

            # ger rid of pop up window
            time.sleep(2)

            try:
                button = driver.find_element(By.CSS_SELECTOR, ".RxNS.RxNS-mod-stretch.RxNS-mod-variant-outline.RxNS-mod-theme-base.RxNS-mod-shape-default.RxNS-mod-spacing-base.RxNS-mod-size-small")
                button.click()
            except:
                pass

            # get the html code
            time.sleep(8) # wait for the prices to load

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
            best_prices.append(min(prices))
        except:
            best_prices.append("None found")
        
    # Create a DataFrame
    resulting_data = {
        'Date': all_dates,
        'Best Price': best_prices,
        'URL': urls
    }

    return(resulting_data)

# test
if __name__ == "__main__":
    get_prices("PRG", "KUT", "08-01", "08-02", "2024")


