from django import forms
from .models import Notepad

class NoteForm(forms.ModelForm):
    class Meta:
        model = Notepad
        fields = ["title", "content", "is_active", "is_pinned"]
