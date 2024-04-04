
# webscraping prices from the skyscanner website

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

url = "https://www.skyscanner.cz/?currency=EUR&locale=en-GB"

response = requests.get(url)
html_content = response.text

# Parse the HTML content
soup = BeautifulSoup(html_content, 'html.parser')

# Extract information (as an example, finding the title)
title = soup.find('title').text

# print(html_content)

# selenium

# Initialize the driver (assuming Chrome)
driver = webdriver.Chrome()  # Ensure chromedriver is in your PATH

# Open the page
driver.get("https://www.skyscanner.cz/?currency=EUR&locale=en-GB")

# Allow time for the page to load (consider using explicit waits instead)
time.sleep(5)

# Example: Locate an input element and change its value
# You'll need to inspect the page and find the correct selectors for the elements you want to interact with
input_element = driver.find_element(By.ID, "originInput-input")
input_element.clear()
input_element.send_keys("Kutaisi (KUT)")

# Submit the form or click the search button
# find the button by its unique identifier and click it
search_button = driver.find_element(By.XPATH, "//button[@aria-label='Search flights']")
search_button.click()

# Wait for results to load
time.sleep(10)

# Extract data from the results page
# This will depend on the structure of the results page
# data = driver.find_element(By.SOME_SELECTOR).text

# Save the data to a file or process it as needed







