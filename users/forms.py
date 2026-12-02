from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User


class StyledFieldsMixin:
    """Добавляет единое оформление полям форм авторизации."""

    def style_fields(self) -> None:
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")


class LoginForm(StyledFieldsMixin, AuthenticationForm):
    """Стандартная проверка Django с русскими подписями полей."""

    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": "Неверный логин или пароль.",
        "inactive": "Эта учётная запись отключена.",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Логин"
        self.fields["password"].label = "Пароль"
        self.style_fields()


class CustomUserCreationForm(StyledFieldsMixin, UserCreationForm):
    """Форма регистрации на основе встроенной UserCreationForm."""

    name = forms.CharField(
        max_length=150,
        label="Имя для отображения",
    )
    email = forms.EmailField(
        required=True,
        label="Электронная почта",
    )
    city = forms.CharField(
        max_length=100,
        required=False,
        label="Город",
    )

    class Meta:
        model = User
        fields = ("username", "name", "email", "city")
        labels = {"username": "Логин"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].label = "Пароль"
        self.fields["password2"].label = "Повторите пароль"
        self.style_fields()

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Этот адрес электронной почты уже зарегистрирован."
            )
        return email

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Укажите имя для отображения.")
        return name


class UserProfileForm(StyledFieldsMixin, forms.ModelForm):
    """Редактирует только профиль текущего пользователя, но не его логин."""

    class Meta:
        model = User
        fields = ("name", "email", "city")
        labels = {
            "name": "Имя для отображения",
            "email": "Электронная почта",
            "city": "Город",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style_fields()

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        existing = User.objects.filter(email__iexact=email).exclude(
            pk=self.instance.pk
        )
        if existing.exists():
            raise forms.ValidationError(
                "Этот адрес электронной почты уже используется."
            )
        return email

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Укажите имя для отображения.")
        return name
