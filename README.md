# Introduction
Welcome to my project! The goal of this project is to create a full stack web application
where users can find data and statistics for NFL games. For reference, this project
is for educational purposes only and will not be utilized for commercial purposes. Below, I
will outline the steps taken up until this point to create this web application. I will also
include a section about future improvements. Unfortunately, this application's full 
functionality can not be utilized when the code is cloned. The information needed to connect to 
the database has been hidden for security reasons.

## Scraping Data
The following website was utilized to scrape date (https://www.rotowire.com/betting/nfl/archive.php).
The Selenium Package was used to scroll through the table while also collecting. Then, the data was 
cleaned and saved in a pandas DataFrame. Lastly, the data was uploaded to a PostgreSQL cloud 
database hosted by Supabase. 
![Website Scraped](photos/website_scraped.jpg "Website Scraped")

## Database
Within PostgreSQL, tables were created to accommodate the incoming data. In total, over 10,000
NFL games, dating back to the early 1980s, were inputted into the tables.
![Database](photos/database.jpg "Database")

## Web Application
The Django infrastructure was used to create the web application. The Home Page of the web 
application application allows an user to select the team and years for data desired.
![Home Page](photos/home_page.jpg "Home Page")
Reminders and warnings help make sure the users inputs allowable years. 
![Home Page Before Button Selection](photos/home_page_before_button_selected.jpg "Home Page Before Button Selection")
The user can then select the button to run calculations. The data will the populate in a tabular
format.
![Home Page After Button Selection](photos/home_page_after_button_selected.jpg "Home Page After Button Selection")
Additionally, appended below the table is statistical summaries of the data such as win record,
spread record, over under record, and average over under.
![Statistics](photos/statistics.jpg "Statistics")