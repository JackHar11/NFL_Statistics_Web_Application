# import requests library
import requests
# import database file
from scraper.supabase_requests import StatsDatabase
# import datetime to get the current year
from datetime import datetime
# import Selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.actions.wheel_input import ScrollOrigin
# import time for program pause
import time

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
        time.sleep(3)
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

            # Find the scrollbar
            table_scroller = driver.find_element(By.XPATH, "//div[@class='webix_ss_vscroll webix_vscroll_y']/div[@class='webix_vscroll_body']")
            # Move the scrollbar down
            actions.move_to_element(table_scroller).send_keys_to_element(table_scroller, Keys.PAGE_DOWN).perform()

            # set the current height of the scrollbar
            current_height = table_scroller.location
            # if current height has not changed, that means that the bottom of the table has been found
            if current_height == previous_height:
                break
            previous_height = current_height

        # Close the browser
        driver.quit()

