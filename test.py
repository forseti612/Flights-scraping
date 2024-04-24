
import pickle
from forex_python.converter import CurrencyRates

file = open('result.pkl', 'rb')

# Load the dictionary from the file
result = pickle.load(file)

rate = 25

sorted_prices = sorted(result["Best Price"])
lowest_five = sorted_prices[:5]
threshold_value = int(lowest_five[-1])

print(int(lowest_five[-1]*rate))
    
""" c = CurrencyRates()
rate = c.get_rate('EUR', 'CZK')

print(1*rate) """

# To do list:
# chrome keeps running in the background even after driver.quit()
# after some I keep getting CAPTCHA, probably need to randomize my ip or some shit? Or randomize the chrome agent options? Do some research or CAPTCHA solver maybe?
# always include links to the website and probably top 3 options, also time it takes to get there and number of changes, is overnight? etc...
# get prices with real time EUR rate instead of *25
# visualize in calendar with heat map
# probably create an UI (desktop, web AP?) for the future