from django.shortcuts import render, HttpResponse
from .forms import ModelRequest
from django.db import connection
import pandas as pd

# Create your views here.
def home(request):
    """
    :param request: Page request
    :return: Rendering of home page
    """
    # Post request (sending data) for database query
    if request.method == "POST":
        form = ModelRequest(request.POST)
        if form.is_valid():
            team_choice = form.cleaned_data['team_choice']
            starting_year = form.cleaned_data['starting_year']
            ending_year = form.cleaned_data['ending_year']

            # open up connection to database
            with connection.cursor() as cursor:
                cursor.execute("""SELECT * FROM game_results_cleaned where (trim("Home Team") = %s or trim("Away Team")
                 = %s) and extract(year from "Date") >= %s and extract(year from "Date") <= %s order by "Date" asc""",
                               [team_choice[0], team_choice[0], starting_year, ending_year])
                rows = cursor.fetchall()
                columns = [col[0] for col in cursor.description]

            # create DataFrame with queries data
            df = pd.DataFrame(rows, columns=columns)
            # convert DataFrame to html
            html_table = dataframe_styling(df)
            # calculate statistics based on data
            statistics = dataframe_statistics(df, team_choice)
            return render(request, 'home.html', {'html_table': html_table, 'form': form, 'statistics': statistics})
        else:
            return render(request, 'home.html', {'form': form})
    # Get request
    else:
        form = ModelRequest()
        return render(request, 'home.html', {'form': form})


def dataframe_styling(df: pd.DataFrame()):
    """
    :param df: DataFrame
    :return: HTML
    """
    # spread adjusted score (i.e. +3 adds three points to the home team's score)
    df['Spread Adjusted Home Score'] = df['Home Score'] + df["Home Line"]
    # adjusting DataFrame so floats are printed with two numbers after decimal point
    # reordering columns
    df = df.reindex(columns=["Date", "Military Time", "Home Team", "Away Team", "Home Score", "Away Score",
                             "Home Line", "Over Under", "Surface", "Weather", "Temperature", "Precipitation Type",
                             "Precipitation %", "Wind Speed", "Spread Adjusted Home Score"])

    # adjusting and applying CSS to DataFrame
    styled_df = df.style.format({'Home Line': "{:.2f}", "Over Under": "{:.2f}", "Temperature": "{:.2f}", "Wind Speed": "{:.2f}"}, na_rep='')\
        .set_table_styles([{"selector": "thead th", "props": [("background-color", "#4CAF50"),
                                                                              ("color", "white"), ("padding", "8px"),
                                                                              ("font-weight", "bold"),
                                                                              ("text_alight", "center")]}, {"selector": "th, td", "props": [("border", "1px black solid !important")]}])
    return styled_df.to_html()

def dataframe_statistics(df: pd.DataFrame, team_choice: str):
    """
    :param df: DataFrame
    :param team_choice: Team Selection
    :return: Dictionary of Statistics
    """
    # getting average. Rounding to two decimal places
    average_over_under = round((df['Over Under'].mean()), 2)
    statistics_dictionary = {'Average Over Under:': average_over_under}
    return statistics_dictionary

