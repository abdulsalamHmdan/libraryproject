from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
 path('student_count_by_city', views.student_count_by_city, name= "books.student_count_by_city"),
]
