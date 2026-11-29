from django import forms


class SongFilterForm(forms.Form):

    query = forms.CharField(
        required=False,
        label="Название или артист",
        widget=forms.TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Поиск...'})
    )
    genre = forms.CharField(
        required=False,
        label="Стиль",
        widget=forms.TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Hip-Hop'})
    )
    release_year = forms.IntegerField(
        required=False,
        label="Год выпуска",
        widget=forms.NumberInput(
            attrs={'class': 'form-control', 'placeholder': '2019'})
    )
