from django import forms

from .models import Request


class RequestForm(forms.ModelForm):
    """Форма создания заявки пользователем."""

    class Meta:
        model = Request
        # user и status назначаются на сервере в RequestCreateView.
        fields = ["query", "genre", "city"]
        widgets = {
            "query": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Кого ищем?",
                    "autocomplete": "off",
                }
            ),
            "genre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Например, инди-рок",
                }
            ),
            "city": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Город или страна",
                }
            ),
        }
        labels = {
            "query": "Название коллектива или исполнителя",
            "genre": "Предпочитаемый жанр",
            "city": "Город / страна",
        }
        help_texts = {
            "query": "Укажите название или опишите, кого вы хотите найти.",
            "genre": "Поле необязательное.",
            "city": "Поле необязательное.",
        }

    def clean_query(self):
        query = self.cleaned_data["query"].strip()
        if len(query) < 3:
            raise forms.ValidationError(
                "Запрос должен содержать минимум 3 символа."
            )
        return query

    def clean_genre(self):
        return self.cleaned_data.get("genre", "").strip()

    def clean_city(self):
        return self.cleaned_data.get("city", "").strip()


class RequestStatusForm(forms.ModelForm):
    """Форма смены статуса, доступная только менеджерам заявок."""

    class Meta:
        model = Request
        fields = ["status"]
        labels = {"status": "Новый статус заявки"}
        widgets = {
            "status": forms.Select(attrs={"class": "form-control"}),
        }
