
# GUI for web_scraper using tkinter

import customtkinter
import web_scraper

rate = 25

customtkinter.set_appearance_mode('dark')
customtkinter.set_default_color_theme('dark-blue')

root = customtkinter.CTk()

root.geometry('560x700')

# function to show the results in new window
def display_result(result):
    # Create a new window
    result_window = customtkinter.CTkToplevel(root)
    result_window.title('Results')
    result_window.geometry('600x400')

    from_city = entry1.get()
    to_city = entry2.get()

    result_window.grid_columnconfigure(0, weight=0)
    result_window.grid_columnconfigure(1, weight=0) 

    # heading
    text = customtkinter.CTkLabel(result_window, text=f"Flight prices from {from_city} to {to_city} during the chosen period:", font=('Roboto', 20))
    text.grid(row = 0, column = 0, sticky="n", padx=25, pady = 25)

    # column titles
    customtkinter.CTkLabel(result_window, text="Date", font=('Roboto', 15)).grid(row = 1, column = 0, padx=5, sticky = "n")
    customtkinter.CTkLabel(result_window, text="Lowest price", font=('Roboto', 15)).grid(row = 1, column = 1, padx=10, sticky = "n")
    # customtkinter.CTkLabel(result_window, text="URL", font=('Roboto', 15)).grid(row = 1, column = 2, padx=10)

    # display the results
    for i, x1 in enumerate(result["Date"]):
        customtkinter.CTkLabel(result_window, text=str(x1), font=('Roboto', 12)).grid(row=i+2, column=0, padx=5, sticky = "n")

    sorted_prices = sorted(result["Best Price"])
    lowest_five = sorted_prices[:3]
    threshold_value = int(lowest_five[-1])*rate

    for i, x2 in enumerate(result["Best Price"]):
        if int(x2)*rate <= threshold_value:
            bg_color = 'green'
            label = customtkinter.CTkFrame(result_window, corner_radius=20)
            label.grid(row=i+2, column=1, padx=10, sticky="n")
            label.configure(bg_color=bg_color)
            customtkinter.CTkLabel(label, text=f"{int(x2)*rate} CZK", font=('Roboto', 12)).grid(row=i+2, column=1, padx=10, sticky = "n")
        else:
            customtkinter.CTkLabel(result_window, text=f"{int(x2)*25} CZK", font=('Roboto', 12)).grid(row=i+2, column=1, padx=10, sticky = "n")

    # for i, x3 in enumerate(result["URL"]):
    # customtkinter.CTkLabel(result_window, text=str(x3), font=('Roboto', 12)).grid(row=i+2, column=2, padx=10)

# function to initiate price_get()
def search_flights():
    # Capture the text from each entry widget
    from_city = entry1.get()
    to_city = entry2.get()
    start_date = entry3.get()
    end_date = entry4.get()
    year = entry5.get()
    
    # Call the web scraper function with these parameters
    result = web_scraper.get_prices(from_city, to_city, start_date, end_date, year)

    display_result(result)

frame = customtkinter.CTkFrame(master = root)
frame.pack(pady = 10, padx = 10, fill = 'both', expand = True)

label_expl = customtkinter.CTkLabel(master=frame, text='Scraping flight prices from kayak website', font=('Roboto', 20)) 
label_expl.pack(pady=12, padx=10)

label = customtkinter.CTkLabel(master=frame, text='App scrapes flight prices from kayak website. Airports need to be codes as per kayak website (just do a search with the two airports you need and look it up in the URL, e.g. Prague = PRG). Dates need to be in the following format with one leading zero if needed: month-day (e.g. 08-14). Estimated run time = number of days * 15 sec. Only searches within one year allowed, searching two much time into the future wont give any results (years ahead), using february during a leap year will possibly fuck up the code, I am too lazy to try. You might get flagged by kayak website as a bot and get a CAPTCHA screen then the script will fail. IMPORTANT: Chrome sometimes does not get closed for some reason and needs to be closed manualy through task manager.', font=('Roboto', 12), wraplength=525)
label.pack(pady=12, padx=10)

label_1 = customtkinter.CTkLabel(master=frame, text="Enter the departing airport code", font=('Roboto', 14))
label_1.pack(pady=2, padx=10)

entry1 = customtkinter.CTkEntry(master = frame, placeholder_text='From')
entry1.pack(pady=12, padx=10)

label_2 = customtkinter.CTkLabel(master=frame, text="Enter the final destination (airport code)", font=('Roboto', 14))
label_2.pack(pady=2, padx=10)

entry2 = customtkinter.CTkEntry(master = frame, placeholder_text='To')
entry2.pack(pady=12, padx=10)

label_3 = customtkinter.CTkLabel(master=frame, text="Enter the starting date of the period", font=('Roboto', 14))
label_3.pack(pady=2, padx=10)

entry3 = customtkinter.CTkEntry(master = frame, placeholder_text='Starting date')
entry3.pack(pady=12, padx=10)

label_4 = customtkinter.CTkLabel(master=frame, text="Enter the ending date of the period", font=('Roboto', 14))
label_4.pack(pady=2, padx=10)

entry4 = customtkinter.CTkEntry(master = frame, placeholder_text='Ending date')
entry4.pack(pady=12, padx=10)

label_5 = customtkinter.CTkLabel(master=frame, text="Enter a year", font=('Roboto', 14))
label_5.pack(pady=2, padx=10)

entry5 = customtkinter.CTkEntry(master = frame, placeholder_text='Year')
entry5.pack(pady=12, padx=10)

button = customtkinter.CTkButton(master = frame, text = 'Search', command = search_flights)
button.pack(pady=12, padx=10)

root.mainloop()
