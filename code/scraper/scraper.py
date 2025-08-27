# import database file
from scraper.supabase_requests import StatsDatabase
# import Selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
# import time for program pause
import time
# import pandas library
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class Scraper:
    """
    This class holds methods that will scrape a website
    """
    def __init__(self):
        """
        This method is the constructor for the Scraper class. It will initialize a dictionary to hold
        the values that are scraped from the website.
        """
        self.table_dictionary_games = {}

    def initiate_parsing(self):
        """
        1. This method will initialize a driver and open the website.
        2. This method then will parse the table that is filled with historical football data
        3. At the end, this method will create a supabase_requests class instance to insert data into the database
        :return: Void
        """

        # Initialize Chrome WebDriver
        driver = webdriver.Chrome()
        # Find and open the website to capture football statistics
        driver.get("https://www.rotowire.com/betting/nfl/archive.php")
        # Allow time for website to be opened
        time.sleep(5)
        # The ActionChains class allows for interaction with html elements (such as clicking etc.)
        actions = ActionChains(driver)

        # variable will be used to hold height of the scrollbar.
        previous_height = 0
        while True:
            # Locate the scrollable table container
            table_container_0 = driver.find_elements(By.CLASS_NAME, "webix_ss_center_scroll")
            # Extract the data within the gridcells
            table_container_1 = table_container_0[0].find_elements(By.XPATH, "//div[@role='gridcell']")

            # Insert data into the dictionary
            for item in table_container_1:
                self.table_dictionary_games[item.get_attribute("aria-rowindex"), item.get_attribute("aria-colindex")] = item.text
            # Pass dictionary to a data frame and clean data
            self.clean_data()

            # Find the scrollbar
            table_scroller = driver.find_element(By.XPATH, "//div[@class='webix_ss_vscroll webix_vscroll_y']/div[@class='webix_vscroll_body']")
            # Move the scrollbar down
            actions.move_to_element(table_scroller).send_keys_to_element(table_scroller, Keys.PAGE_DOWN).perform()
            time.sleep(1)
            # set the current height of the scrollbar
            current_height = table_scroller.location
            # if current height has not changed, that means that the bottom of the table has been found
            if current_height == previous_height:
                break
            previous_height = current_height

        # Close the browser
        driver.quit()

    def clean_data(self):
        """
        This method takes in a dictionary, and cleans the data for insertion into the database
        :return: Void
        """
        # dataframe
        df = pd.DataFrame()
        # iterate through keys and values within dictionary. Two keys for every one value
        for key, value in self.table_dictionary_games.items():
            key_one = int(list(key)[0])
            key_two = int(list(key)[1])
            df.loc[key_one, key_two] = value

        pd.set_option('display.max_columns', None)
        # create a new dataframe to take the database format
        df_format = pd.DataFrame()
        df_format[['Home Team', 'Away Team']] = df[1].str.split("@", expand=True)
        df_format[['Home Score', 'Away Score']] = df[5].str.split("-", expand=True)
        df_format['Week'] = df[4]
        df['Integer Months'] = df[2].str.split(" ").str[0]
        df['Integer Months'] = [self.month_to_integer(month_string) for month_string in df['Integer Months']]
        df['Integer Days'] = df[2].str.split(" ").str[1]
        df['Time'] = df[2].str.split(" ").str[2]
        df['Morning Evening'] = df[2].str.split(" ").str[3]
        df_format['Time'] = np.where(df['Morning Evening'] == "PM", df['Year'] + 1, df['Time'])

        df['Year'] = df[3].astype(int)
        df['Year'] = np.where(df['Integer Months'] < 4, df['Year'] + 1, df['Year'])
        df_format['Date'] = df['Year'].astype(str) + "-" + df['Integer Months'].astype(str) + "-" + df['Integer Days'].astype(str)
        df_format['Week'] = df[4]
        df_format['Over Under'] = df[6]
        df_format['Home Line'] = df[7]
        df_format['Surface'] = df[8]
        df_format['Weather'] = df[9]
        df_format['Temperature'] = df[10]
        df_format['Precipitation Type'] = df[11]
        df_format['Precipitation %'] = df[12]
        df_format['Wind Speed'] = df[13]

        print(df)
        print(df_format)
        # clear dictionary
        self.table_dictionary_games.clear()

    def month_to_integer(self, month: str):
        """
        This method returns the equivalent integer of the month
        :param month: string of month
        :return: int
        """
        if month == "Aug":
            return 8
        elif month == "Sep":
            return 9
        elif month == "Oct":
            return 10
        elif month == "Nov":
            return 11
        elif month == "Dec":
            return 12
        elif month == "Jan":
            return 1
        else:
            return 2
