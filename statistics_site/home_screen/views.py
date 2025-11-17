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
            statistics = dataframe_statistics(df)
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
    styled_df = df.style.set_table_styles([{"selector": "th", "props": [("background-color", "#4CAF50"), ("color", "white"), ("padding", "8px")]}])
    return styled_df.to_html()

def dataframe_statistics(df: pd.DataFrame):
    average_over_under = df['Over Under'].mean()
    return average_over_under