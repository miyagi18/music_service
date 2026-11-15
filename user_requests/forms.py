from django import forms
from .models import Request


class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['user', 'query', 'genre', 'city']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'query': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Кого ищем?'}),
            'genre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Жанр (необязательно)'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Город (необязательно)'}),
        }
        labels = {
            'query': 'Название коллектива',
            'genre': 'Жанр',
            'city': 'Город/Страна',
        }

    # Валидация: проверяем, что в поле "query" больше 2 символов
    def clean_query(self):
        query = self.cleaned_data.get('query')
        if len(query) < 3:
            raise forms.ValidationError(
                "Запрос должен содержать минимум 3 символа!")
        return query
