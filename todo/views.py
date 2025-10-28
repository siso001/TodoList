from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
import datetime


from django.urls import reverse_lazy, reverse

from django.utils.timezone import now

from .models import Todo, Tag

from .forms import TodoForm, TaskSearchForm, TagForm

from django.shortcuts import get_object_or_404, redirect

class TodoList(ListView):
  model = Todo
  context_object_name = "tasks"
  template_name = "task_list.html"
  
  def get_queryset(self):
    # 未完了から完了へ、優先度が高い順に、さらに同じ優先度の中で期限が早いものから遅いものへと表示される
    queryset = Todo.objects.order_by('is_completed', '-priority', 'deadline')
    search_query = self.request.GET.get('search_query')
    if search_query:
      queryset = queryset.filter(title__icontains=search_query)
    return queryset

class TodoDetail(DetailView):
  model = Todo
  context_object_name = "task"

class TodoCreate(CreateView):
  model = Todo
  form_class = TodoForm
  success_url = reverse_lazy("list")

  def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context['system_colors'] = [
      {"name": "Red", "hex": "#ff4242"},
      {"name": "Orange", "hex": "#ffa500"},
      {"name": "Yellow", "hex": "#ffcc00"},
      {"name": "Green", "hex": "#00a86b"},
      {"name": "Blue", "hex": "#009de0"},
      {"name": "Purple", "hex": "#b464a6"},
      {"name": "Black", "hex": "#000"},
      {"name": "White", "hex": "#fff"},
    ]
    return context

class TagCreate(CreateView):
  model = Tag
  form_class = TagForm
  success_url = reverse_lazy("list")
  
  def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context['system_colors'] = [
      {"name": "Red", "hex": "#ff4242"},
      {"name": "Orange", "hex": "#ffa500"},
      {"name": "Yellow", "hex": "#ffcc00"},
      {"name": "Green", "hex": "#00a86b"},
      {"name": "Blue", "hex": "#009de0"},
      {"name": "Purple", "hex": "#b464a6"},
      {"name": "Black", "hex": "#000"},
      {"name": "White", "hex": "#fff"},
    ]
    return context


class TodoUpdate(UpdateView):
  model = Todo
  form_class = TodoForm
  success_url = reverse_lazy("list")
  
  def form_valid(self, form):
    return super().form_valid(form)
  
  def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context['task'] = self.get_object() 
    context['system_colors'] = [
      {"name": "Red", "hex": "#ff4242"},
      {"name": "Orange", "hex": "#ffa500"},
      {"name": "Yellow", "hex": "#ffcc00"},
      {"name": "Green", "hex": "#00a86b"},
      {"name": "Blue", "hex": "#009de0"},
      {"name": "Purple", "hex": "#b464a6"},
      {"name": "Black", "hex": "#000"},
      {"name": "White", "hex": "#fff"},
    ]
    return context


class TodoDelete(DeleteView):
  model = Todo
  context_object_name = "task"
  success_url = reverse_lazy("list")

def update_is_completed(request, pk):  
  if request.method == 'POST':
    task = get_object_or_404(Todo, pk=pk)
    is_completed = request.POST.get("completed") == "on"
    task.is_completed = 'is_completed' in request.POST
    task.save()
  return redirect('list')



# Create your views here.
def index(request):
    return HttpResponse("<h1>Hello World</h1>")