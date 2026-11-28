from django.shortcuts import render, HttpResponse
from .forms import ModelRequest
from django.db import connection
import pandas as pd
import nflreadpy as nfl

# Create your views here.
def home(request):
    """
    :param request: Page request
    :return: Rendering of home page
    """
    # Get request (sending data) for database query
    form = ModelRequest()
    return render(request, 'home.html', {'form': form})


def table_insert(request):
    """
    :param request: Page request
    :return: Rendering of table request
    """
    # Get request (sending data) for database query
    if request.method == "GET":
        form = ModelRequest(request.GET)
        if form.is_valid():
            team_choice = form.cleaned_data['team_choice']
            starting_year = form.cleaned_data['starting_year']
            ending_year = form.cleaned_data['ending_year']
            
            validYears = []
            if (ending_year - starting_year) > 1:
                validYears.extend([starting_year, ending_year - 1, ending_year])
            elif (ending_year - starting_year) > 0:
                validYears.extend([starting_year, ending_year])
            else:
                validYears.append(starting_year)

            # Load all available team level stats
            team_stats = nfl.load_team_stats(validYears).to_pandas()
            data = team_stats.to_dict(orient='records')  # [{'Name': 'Alice', 'Age': 25}, ...]
            columns = team_stats.columns.tolist()

            table = create_dynamic_table(data)

            return render(request, 'table_insert.html', {'data': table, 'columns': columns})
            # return render(request, 'home.html', {'html_table': team_stats.to_html(classes=['table', 'table-bordered', 'table-striped', 'table-hover'], index=False), 'form': form})
    else:
        return render(request, 'partial.html', {})
