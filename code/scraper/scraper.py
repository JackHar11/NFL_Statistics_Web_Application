# import requests library
import requests
# import BeautifulSoup and Comment
from bs4 import BeautifulSoup, Comment
# import database file
from scraper.supabase_requests import StatsDatabase
# import datetime to get the current year
from datetime import datetime
# import Selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class Scraper:
    def __init__(self):
        self.table_list_year_summaries = []

    def initiate_parsing(self):
        # Initialize WebDriver
        driver = webdriver.Chrome()

        # Open the webpage
        driver.get("https://www.rotowire.com/betting/nfl/archive.php")

        # Locate the scrollable table container
        table_container = driver.find_element(By.XPATH, "//div[@class='scrollable-table']")

        # Scroll within the table to load all rows
        for _ in range(10):  # Adjust range based on the number of rows to load
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", table_container)
            time.sleep(1)  # Wait for rows to load

        # Extract rows after scrolling
        rows = table_container.find_elements(By.XPATH, ".//tr")
        for row in rows:
            print(row.text)

        # Close the browser
        driver.quit()













    # # Constructor
    # def __init__(self):
    #     # Create a list to hold all table data
    #     self.table_list_year_summaries = []
    #     # Create a list of all team three letter abbreviations. Useful for parsing pro football reference
    #     self.team_names = ["dal", "mia", "sfo", "rav", "det", "buf", "phi", "ram", "nor", "clt", "cle", "gnb",
    #                        "sdg", "htx", "jax", "kan", "cin", "sea", "chi", "den", "tam", "min", "rai", "crd",
    #                        "was", "atl", "oti", "pit", "nyj", "nyg", "nwe", "car"]
    #
    # def initiate_parsing(self):
    #     # getting data from 2015 to 2024
    #     first_year = 2010
    #
    #     while first_year < datetime.now().year:
    #         # Creating a URL
    #         url_string = "https://www.pro-football-reference.com/years/" + str(first_year) + "/index.htm"
    #         # Creating a Server Response class object
    #         r = requests.get(url_string)
    #         # Creating a Beautiful Soup Class Object
    #         soup = BeautifulSoup(r.content, 'html5lib')
    #         # Parse the tables of year summaries
    #         self.initiate_parsing_year_summary(soup, first_year)
    #         # increasing the year by one
    #         first_year += 1
    #
    #     # attempt to parse through each team's specific statistics
    #
    #     first_year = 2010
    #     while first_year < datetime.now().year:
    #         for team in self.team_names:
    #             # Creating a URL
    #             url_string = "https://www.pro-football-reference.com/teams/" + team + "/" + str(first_year) + ".htm"
    #             r = requests.get(url_string)
    #             # Creating a Beautiful Soup Class Object
    #             soup = BeautifulSoup(r.content, 'html5lib')
    #             # Parse the tables of teams
    #             self.initiate_parsing_teams(first_year, team)
    #         # increasing the year by one
    #         first_year += 1
    #
    #     r = requests.get("https://www.rotowire.com/betting/nfl/archive.php")
    #     soup = BeautifulSoup(r.content, 'html5lib')
    #     print(soup.contents)
    #
    # # Start Parsing Through Year Summary Tables
    # def initiate_parsing_year_summary(self, soup, first_year) -> None:
    #     # For some reason, most tables are commented out improperly within html script (bad html)
    #     # Need to isolate commented out tables and then parse
    #     # Used stack overflow to help craft this lambda function
    #     for tag in soup.find_all(string=lambda tag_lambda: isinstance(tag_lambda, Comment)):
    #         tag_string = str(tag)
    #         # Run through BeautifulSoup again now that tables within comments are found
    #         soup_temp = BeautifulSoup(tag_string, 'html5lib')
    #
    #         # iterate through table data cells to assign 0 to empty cells.
    #         # Fixes formatting of tables
    #         for tag_string in soup_temp.find_all("td"):
    #             if not tag_string.string:
    #                 tag_string.string = "0"
    #
    #         # separate all table row data by commas
    #         # printing all table captions and table rows
    #         for tag_temp in soup_temp.find_all(name=["tr", "caption"]):
    #             tag_temp_comma_separated = tag_temp.get_text(separator=",")
    #             # removes column names. Table field names will be hard coded instead within Supabase
    #             if not tag_temp_comma_separated.count("\n") > 1:
    #                 tag_temp_comma_separated = str(first_year) + "," + tag_temp_comma_separated
    #                 self.table_list_year_summaries.append(tag_temp_comma_separated)
    #                 # print(tag_temp_comma_separated)
    #     # add scraped data to the database
    #     # self.add_to_database()
    #
    #
    # def initiate_parsing_teams(self, year, team):
    #     # Creating a URL
    #     url_string = "https://www.pro-football-reference.com/teams/dal/2023.htm"
    #     # Creating a Server Response class object
    #     r = requests.get(url_string)
    #     # Run through BeautifulSoup again now that tables within comments are found
    #     soup_temp = BeautifulSoup(r.content, 'html5lib')
    #     # iterate through table data cells to assign 0 to empty cells.
    #     # Fixes formatting of tables
    #     for tag_string in soup_temp.find_all("td"):
    #         if not tag_string.string:
    #             tag_string.string = "0"
    #
    #     # separate all table row data by commas
    #     # printing all table captions and table rows
    #     for tag_temp in soup_temp.find_all(name=["tr", "caption"]):
    #         tag_temp_comma_separated = tag_temp.get_text(separator=",")
    #         # removes column names. Table field names will be hard coded instead within Supabase
    #
    #         # remove double commas
    #         flag = True
    #         while flag:
    #             # loop will keep repeating until all double commas are removed
    #             tag_temp_replacement = tag_temp_comma_separated.replace(", ,", ",")
    #             if tag_temp_replacement == tag_temp_comma_separated:
    #                 flag = False
    #             tag_temp_comma_separated = tag_temp_replacement
    #
    #         if not tag_temp_comma_separated.count("\n") > 1:
    #             tag_temp_comma_separated = str(year) + "," + team + "," + tag_temp_comma_separated
    #             self.table_list_year_summaries.append(tag_temp_comma_separated)
    #             print(tag_temp_comma_separated)
    #     # add scraped data to the database
    #     # self.add_to_database()
    #
    # def add_to_database(self):
    #     connect_to_database = StatsDatabase()
    #     connect_to_database.add_data(self.table_list.year_summaries)