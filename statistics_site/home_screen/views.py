from django.shortcuts import render, HttpResponse
from .forms import ModelRequest
from django.db import connection

# Create your views here.
def home(request):
    form = ModelRequest()
    return render(request, "home.html", {'form': form})

def process_data(request):
    if request.method == "POST":
        form = ModelRequest(request.POST)
        if form.is_valid():
            team_choice = form.cleaned_data['team_choice']
            starting_year = form.cleaned_data['starting_year']
            ending_year = form.cleaned_data['ending_year']
            print("Accessed")

            with connection.cursor() as cursor:
                cursor.execute("""SELECT * FROM game_results_cleaned where team_choice = %s,
                extract(year from date) >= %s, extract(year from date) <= %s""",
                               [team_choice, starting_year, ending_year])
                rows = cursor.fetchall()
                columns = [col[0] for col in cursor.description]

            df = pd.DataFrame(rows, columns=columns)
            html_table = df.to_html()
            return render(request, 'home.html', {'html_table': html_table})

