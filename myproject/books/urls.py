from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_dashboard, name='book_dashboard'),
    path('add/', views.add_book, name='add_book'),
]