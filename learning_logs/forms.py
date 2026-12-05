
"""Forms for the Learning Log application."""

from django import forms

from .models import Topic, Entry


class TopicForm(forms.ModelForm):
    """Form for adding a new learning topic."""

    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}


class EntryForm(forms.ModelForm):
    """Form for adding or editing a learning entry."""

    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {
            'text': forms.Textarea(attrs={'cols': 80})
        }
