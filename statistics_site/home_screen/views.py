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
            df = dataframe_setup(df)
            # calculate statistics based on data
            statistics = dataframe_statistics(df, team_choice[0])
            # return styled DataFrame
            html_table = dataframe_styling(df)
            return render(request, 'home.html', {'html_table': html_table, 'form': form, 'statistics': statistics})
        else:
            return render(request, 'home.html', {'form': form})
    # Get request
    else:
        form = ModelRequest()
        return render(request, 'home.html', {'form': form})


def dataframe_setup(df: pd.DataFrame()):
    """
    :param df: DataFrame
    :return: HTML
    """

    # calculating wins, losses, spread wins, spread losses, and over under wins/losses
    df['Selected Team Win'] = 0
    df['Selected Team Cover'] = 0
    df['Total Went Over'] = 0

    # reordering columns
    df = df.reindex(columns=["Date", "Military Time", "Home Team", "Away Team", "Home Score", "Away Score",
                             "Home Line", "Over Under", "Surface", "Weather", "Temperature", "Precipitation Type",
                             "Precipitation %", "Wind Speed", "Selected Team Win", "Selected Team Cover", "Total Went Over"])
    return df

def dataframe_styling(df: pd.DataFrame):
    """
    :param df: DataFrame
    :return: DataFrame in html format
    """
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

    wins = 0
    losses = 0
    ties = 0
    spread_wins = 0
    spread_losses = 0
    spread_ties = 0
    over_count = 0
    under_count = 0
    over_under_tie_count = 0

    # calculating wins, losses, spread wins, spread losses, and over under wins/losses
    for index, row in df.iterrows():
        # checking for wins and spread covers
        if row['Home Team'].replace(" ", "") == team_choice:
            if row['Home Score'] > row['Away Score']:
                df.loc[index, 'Selected Team Win'] = "Yes"
                wins += 1
            elif row['Home Score'] < row['Away Score']:
                df.loc[index, 'Selected Team Win'] = "No"
                losses += 1
            else:
                df.loc[index, 'Selected Team Win'] = "Tie"
                ties += 1

            if (row['Home Score'] + row['Home Line']) > row['Away Score']:
                df.loc[index, 'Selected Team Cover'] = "Yes"
                spread_wins += 1
            elif (row['Home Score'] + row['Home Line']) < row['Away Score']:
                df.loc[index, 'Selected Team Cover'] = "No"
                spread_losses += 1
            else:
                df.loc[index, 'Selected Team Cover'] = "Tie"
                spread_ties += 1
        else:
            if row['Home Score'] < row['Away Score']:
                df.loc[index, 'Selected Team Win'] = "Yes"
                wins += 1
            elif row['Home Score'] > row['Away Score']:
                df.loc[index, 'Selected Team Win'] = "No"
                losses += 1
            else:
                df.loc[index, 'Selected Team Win'] = "Tie"
                ties += 1

            if (row['Home Score'] + row['Home Line']) < row['Away Score']:
                df.loc[index, 'Selected Team Cover'] = "Yes"
                spread_wins += 1
            elif (row['Home Score'] + row['Home Line']) > row['Away Score']:
                df.loc[index, 'Selected Team Cover'] = "No"
                spread_losses += 1
            else:
                df.loc[index, 'Selected Team Cover'] = "Tie"
                spread_ties += 1

        if (row['Home Score'] + row['Away Score']) > row["Over Under"]:
            df.loc[index, "Total Went Over"] = "Yes"
            over_count += 1
        elif (row['Home Score'] + row['Away Score']) < row["Over Under"]:
            df.loc[index, "Total Went Over"] = "No"
            under_count += 1
        else:
            df.loc[index, "Total Went Over"] = "Tie"
            over_under_tie_count += 1

    # getting average. Rounding to two decimal places
    average_over_under = round((df['Over Under'].mean()), 2)

    wins_losses_record = str(wins) + "-" + str(losses) + "-" + str(ties)
    spread_record = str(spread_wins) + "-" + str(spread_losses) + "-" + str(spread_ties)
    over_under_record = str(over_count) + "-" + str(under_count) + "-" + str(over_under_tie_count)


    statistics_dictionary = {'Record': wins_losses_record, 'ATS Record': spread_record,
                             'Over/Under Record': over_under_record,'Average Over Under': average_over_under}

    return statistics_dictionary

