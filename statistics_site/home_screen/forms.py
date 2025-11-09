from django import forms

class ModelRequest(forms.Form):
    team_options = (('DET', 'DET'), ('TEN', 'TEN'), ('IND', 'IND'))
    # 'BLC', 'GB', 'LAD', 'CHI', 'STL', 'WAS', 'NE', 'PIT', 'HOO', 'NYG', 'KC', 'SF', 'SEA', 'CAR', 'CLE', 'ARI', 'OAK', 'MIN', 'BUF', 'TNO', 'NYJ', 'LAC', 'SLC', 'ATL', 'LV', 'TB', 'SD', 'PHO', 'HOU', 'CIN', 'BAL', 'DAL', 'PHI', 'DEN', 'LAR', 'MIA', 'NO', 'JAX')
    starting_year = forms.IntegerField(required=True, min_value=1983, max_value=2025, label="Starting Year",
                                       help_text="Enter a valid year between 1983 and 2025.")
    ending_year = forms.IntegerField(required=True, min_value=1983, max_value=2025, label="Ending Year",
                                     help_text="Enter a valid year between 1983 and 2025.")
    team_choice = forms.MultipleChoiceField(choices=team_options)