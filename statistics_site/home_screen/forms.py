from django import forms


class ModelRequest(forms.Form):
    """
    :class variable - team_options: NFL Team list
    :class variable - starting_year: Starting Year for Consideration
    :class variable - ending_year: Ending Year for Consideration
    :class variable - team_choice: Multiple Choice Field to select NFL team
    """
    team_options = (('DET', 'DET'), ('TEN', 'TEN'), ('IND', 'IND'), ('BLC', 'BLC'), ('GB', 'GB'), ('LAD', 'LAD'),
                    ('CHI', 'CHI'), ('STL', 'STL'), ('WAS', 'WAS'), ('NE', 'NE'), ('PIT', 'PIT'), ('HOO', 'HOO'),
                    ('NYG', 'NYG'), ('KC', 'KC'), ('SF', 'SF'), ('SEA', 'SEA'), ('CAR', 'CAR'), ('CLE', 'CLE'),
                    ('ARI', 'ARI'), ('OAK', 'OAK'), ('MIN', 'MIN'), ('BUF', 'BUF'), ('TNO', 'TNO'), ('NYJ', 'NYJ'),
                    ('LAC', 'LAC'), ('SLC', 'SLC'), ('ATL', 'ATL'), ('LV', 'LV'), ('TB', 'TB'), ('SD', 'SD'),
                    ('PHO', 'PHO'), ('HOU', 'HOU'), ('CIN', 'CIN'), ('BAL', 'BAL'), ('DAL', 'DAL'), ('PHI', 'PHI'),
                    ('DEN', 'DEN'), ('LAR', 'LAR'), ('MIA', 'MIA'), ('NO', 'NO'), ('JAX', 'JAX'))
    starting_year = forms.IntegerField(required=True, min_value=2023, max_value=2025, label="Starting Year:",
                                       help_text="Enter a valid year between 2023 and 2025.")
    ending_year = forms.IntegerField(required=True, min_value=2023, max_value=2025, label="Ending Year:",
                                     help_text="Enter a valid year between 2023 and 2025.")
    team_choice = forms.MultipleChoiceField(choices=team_options, label="",
                                            widget=forms.SelectMultiple(attrs={'size': 7, 'style': 'width:40%;', 'id': 'id_for_team_choice'}))

    def clean(self):
        """
        :return: error-checked data
        """
        cleaned_data = super().clean()
        starting_year = cleaned_data.get('starting_year')
        ending_year = cleaned_data.get('ending_year')

        # Verifying that ending year is greater than starting year
        if starting_year is not None and ending_year is not None:
            if ending_year <= starting_year:
                raise forms.ValidationError(
                    "Ending year must be greater than starting year!"
                )
        return cleaned_data


