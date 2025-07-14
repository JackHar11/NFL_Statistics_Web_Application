# import requests library
import requests
# import BeautifulSoup and Comment
from bs4 import BeautifulSoup, Comment

# Password to database: phoenixStatistics99!temp

class Scraper:
    # Constructor
    def __init__(self):
        # Creating a Server Response class object
        self.r = requests.get('https://www.pro-football-reference.com/years/2024/index.htm')
        # Creating a Beautiful Soup Class Object
        self.soup = BeautifulSoup(self.r.content, 'html5lib')
        # Initiate Parsing
        self.initiate_parsing()

    # Start Parsing Through Tables
    def initiate_parsing(self):
        # For some reason, the important tables are commented out improperly within html script (bad html)
        # Need to isolate commented out tables and then parse.
        # Used stack overflow for this lambda function
        for tag in self.soup.find_all(string=lambda tag_lambda: isinstance(tag_lambda, Comment)):
            tag_string = str(tag)
            # Run through BeautifulSoup again now that comments are removed
            soup_temp = BeautifulSoup(tag_string, 'html5lib')

            # iterate through table data cells to assign 0 to empty cells.
            # This issue was messing up formatting of tables
            for tag_string in soup_temp.find_all("td"):
                if not tag_string.string:
                    tag_string.string = "0"

            # separate all table row data by commas
            # finding all table captions and table rows
            for tag_temp in soup_temp.find_all(name=["tr", "caption"]):
                tag_temp_comma_separated = tag_temp.get_text(separator=",")
                # removes column names
                if not tag_temp_comma_separated.count("\n") > 1:
                    print(tag_temp_comma_separated)

    # Utilized stack overflow for help: https://stackoverflow.com/questions/3368969/find-string-between-two-substrings
    # May or may not use this function
    @staticmethod
    def find_between(tag_string):
        try:
            start = tag_string.index("Team Offense Table") + len("Team Offense Table")
            end = tag_string.index("/table", start)
            return tag_string[start:end]
        except ValueError:
            return ""




