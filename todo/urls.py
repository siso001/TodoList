from django.urls import path
from . import views
from .views import TodoList, TodoDetail, TodoCreate, TodoUpdate, TodoDelete, TagCreate

urlpatterns = [
  path("", TodoList.as_view(), name="list"),
  path("detail/<int:pk>", TodoDetail.as_view(), name="detail"),
  path("create/", TodoCreate.as_view(), name="create"),
  path("tag/create/", TagCreate.as_view(), name="tag_create"),
  path("update/<int:pk>", TodoUpdate.as_view(), name="update"),
  path("delete/<int:pk>", TodoDelete.as_view(), name="delete"),
  path('task/<int:pk>/update_is_completed/', views.update_is_completed, name='update_is_completed'),
]