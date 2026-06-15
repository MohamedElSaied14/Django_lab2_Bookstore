from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "desc", "rate"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-input", "placeholder": "Enter book title"}),
            "desc": forms.Textarea(attrs={"class": "form-input", "rows": 4, "placeholder": "Enter description"}),
            "rate": forms.NumberInput(attrs={"class": "form-input", "min": 0, "max": 5, "step": 0.1}),
        }
