from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
   path('',views.register, name='register'),
   path('login/', views.login, name='login'),
   path('todopage/', views.todopage, name='todopage'),
   path('edit_todo/<int:srno>', views.edit_todo, name='edit_todo'),
   path('delete_todo/<int:srno>', views.delete_todo, name='delete_todo'),
]
     # Include the app's URLs

