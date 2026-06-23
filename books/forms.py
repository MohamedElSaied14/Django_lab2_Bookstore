from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Book, Category


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"class": "form-input", "placeholder": "Enter email"}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ("email",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-input")


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "desc", "rate", "categories"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-input", "placeholder": "Enter book title (10-50 chars)"}),
            "desc": forms.Textarea(attrs={"class": "form-input", "rows": 4, "placeholder": "Enter description"}),
            "rate": forms.NumberInput(attrs={"class": "form-input", "min": 0, "max": 5, "step": 0.1}),
            "categories": forms.CheckboxSelectMultiple(attrs={"class": "form-checkbox-list"}),
        }

