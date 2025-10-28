from django import forms
from .models import Todo, Tag

class TodoForm(forms.ModelForm):
  class Meta:
    model = Todo
    fields = ['title', 'description', 'deadline', 'priority', 'tags', 'color']
    widgets = {
      'title': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_title', 'placeholder': 'タスク名'}),
      'description': forms.Textarea(attrs={'class': 'form-control', 'id': 'id_description', 'placeholder': '詳細'}),
      'deadline': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'id': 'id_deadline'}),
      'priority': forms.Select(attrs={'class': 'form-select', 'id': 'id_priority'}),
      'tags': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_tags', 'placeholder': 'タグ'}),
      'color': forms.TextInput(attrs={'id': 'select_color', 'name': 'id_color', 'placeholder': '色', 'type': 'color', 'class': 'id_color'}),
    }

class TagForm(forms.ModelForm):
  class Meta:
    model = Tag
    fields = ['title', 'color']
    widgets = {
      'title': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_title', 'placeholder': 'タスク名'}),
      'color': forms.TextInput(attrs={'id': 'select_color', 'name': 'id_color', 'placeholder': '色', 'type': 'color', 'class': 'id_color'}),
    }


class TaskSearchForm(forms.Form):
  search_query = forms.CharField(label='Search', max_length=100, required=False)