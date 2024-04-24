
import web_scraper

result = web_scraper.get_prices("PRG", "KUT", "08-01", "08-02", "2024")

print(result)


# To do list:
# chrome keeps running in the background even after driver.quit()
# after some I keep getting CAPTCHA, probably need to randomize my ip or some shit? Or randomize the chrome agent options? Do some research or CAPTCHA solver maybe?
# always include links to the website and probably top 3 options, also time it takes to get there and number of changes, is overnight? etc...
# get prices in czk instead of EUR with actual rates
# visualize in calendar with heat map
# probably create an UI (desktop, web AP?) for the future
# Add estimated run time (45 secs per each day)