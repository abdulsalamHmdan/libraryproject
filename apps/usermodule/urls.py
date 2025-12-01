from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
 path('student_count_by_city', views.student_count_by_city, name= "users.student_count_by_city"),
 path('task1/list', views.list_students, name='list_students'),
 path('task1/add', views.add_student, name='add_student'),
 path('task1/update/<int:id>', views.update_student, name='update_student'),
 path('task1/delete/<int:id>', views.delete_student, name='delete_student'),
 path('task2/list', views.list_students2, name='list_students2'),
 path('task2/add', views.add_student2, name='add_student2'),
 path('task3/upload', views.upload_image, name='upload_image'),
]
