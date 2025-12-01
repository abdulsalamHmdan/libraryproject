"""
URL configuration for libraryproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
 path('', views.index, name= "books.index"),
 path('list_books/', views.list_books, name= "books.list_books"),
 path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
 path('aboutus/', views.aboutus, name="books.aboutus"),
 path('html5/links', views.links_page, name='links_page'),
 path('html5/text/formatting', views.text_formatting_page, name='text_formatting_page'),
 path('html5/listing', views.listing_page, name='listing_page'),
 path('html5/tables', views.tables_page, name='tables_page'),
 path('search', views.search_page, name='search_page'),
 path('simple/query', views.simple_query, name='simple_query'),
 path('complex/query', views.complex_query, name='complex_query'),
 path('lab8/task1', views.lab8_t1, name='lab8_t1'),
 path('lab8/task2', views.lab8_t2, name='lab8_t2'),
 path('lab8/task3', views.lab8_t3, name='lab8_t3'),
 path('lab8/task4', views.lab8_t4, name='lab8_t4'),
 path('lab8/task5', views.lab8_t5, name='lab8_t5'),
 path('lab9/task1', views.lab9_t1, name='lab9_t1'),
 path('lab9/task2', views.lab9_t2, name='lab9_t2'),
 path('lab9/task3/<int:id>', views.lab9_t3, name='lab9_t3'),
 path('lab9/task4/<int:id>', views.lab9_t4, name='lab9_t4'),
 path('lab9_part2/listbooks', views.list_books_part2, name='list_books_part2'),
path('lab9_part2/addbook', views.add_book_part2, name='add_book_part2'),
path('lab9_part2/editbook/<int:id>', views.edit_book_part2, name='edit_book_part2'),
path('lab9_part2/deletebook/<int:id>', views.delete_book_part2, name='delete_book_part2'),
]
