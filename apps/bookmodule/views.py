from django.shortcuts import render, HttpResponse, redirect,get_object_or_404
from django.http import JsonResponse
from .models import Book 
from django.db.models import Q,Count, Sum, Avg, Max, Min 
import joblib
import pandas as pd
import json
from django.views.decorators.csrf import csrf_exempt
import time
from .forms import BookForm


def index(request):
    return render(request, "bookmodule/index.html")

def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    print(bookId)
    return render(request, "bookmodule/one_book.html",{"bookId":bookId})


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")

def links_page(request):
    return render(request, 'bookmodule/links.html')

def text_formatting_page(request):
    return render(request, 'bookmodule/formatting.html')

def listing_page(request):
    return render(request, 'bookmodule/listing.html')

def tables_page(request):
    return render(request, 'bookmodule/tables.html')

def simple_query(request): 
    # mybook = Book.objects.create(title = 'Continuous Delivery', author = 'J.Humble and D.Farley', edition = 1) 
    # mybook.save()
    mybooks = Book.objects.filter(title__icontains = 'Continuous')
    return render(request, 'bookmodule/bookList.html', {'book':mybooks}) 

def complex_query(request): 
    mybooks = Book.objects.filter(author__isnull = False).filter(title__icontains='Continuous').filter(edition__gte =1).exclude(price__gte = 100)[:10] 
    if len(mybooks)>=1: 
        return render(request, 'bookmodule/bookList.html', {'book':mybooks}) 
    else: 
        return render(request, 'bookmodule/index.html')


def lab8_t1(request): 
    mybooks = Book.objects.filter(price__lte = 80) 
    return render(request, 'bookmodule/bookList.html', {'book':mybooks}) 

def lab8_t2(request): 
    mybooks = Book.objects.filter(Q(title__icontains='qu') | Q(author__icontains='qu'),edition__gt=3) 
    return render(request, 'bookmodule/bookList.html', {'book':mybooks}) 

def lab8_t3(request):
    edition_cond = Q(edition__lte=3)
    title_has_qu = Q(title__icontains='qu')
    author_has_qu = Q(author__icontains='qu')
    no_qu_cond = ~(title_has_qu | author_has_qu)
    mybooks = Book.objects.filter(edition_cond & no_qu_cond)     
    return render(request, 'bookmodule/bookList.html', {'book':mybooks}) 


def lab8_t4(request):
    mybooks = Book.objects.filter().order_by("title") 
    return render(request, 'bookmodule/bookList.html', {'book':mybooks}) 


def lab8_t5(request):
    stats = Book.objects.aggregate(
        book_count=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/stats.html', {'stats':stats}) 


def _getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
    book2= {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]


def search_page(request):

    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        books = _getBooksList() 
        newBooks = []
        
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower():
                contained = True
            if not contained and isAuthor and string in item['author'].lower():
                contained = True
                
            if contained:
                newBooks.append(item)
        print(newBooks)
        return render(request, 'bookmodule/bookList.html', {'book': newBooks})


    else:
        return render(request, 'bookmodule/search.html')


def lab9_t1(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/listbooks.html', {'books': books})

def lab9_t2(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        Book.objects.create(title=title, author=author, price=price)
        return redirect('lab9_t1')
    
    return render(request, 'bookmodule/addbook.html')
def lab9_t3(request, id):
    book = get_object_or_404(Book, id=id)
    
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.save()
        return redirect('lab9_t1')
        
    return render(request, 'bookmodule/editbook.html', {'book': book})
def lab9_t4(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab9_t1')


def list_books_part2(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part2/listbooks.html', {'books': books})

def add_book_part2(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_books_part2')
    else:
        form = BookForm()
        
    return render(request, 'bookmodule/lab9_part2/addbook.html', {'form': form})
def edit_book_part2(request, id):
    book = get_object_or_404(Book, id=id)
    
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('list_books_part2')
    else:
        form = BookForm(instance=book)
        
    return render(request, 'bookmodule/lab9_part2/editbook.html', {'form': form})

def delete_book_part2(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('list_books_part2')





























# Create your views here.
# def home(request):
#     # return HttpResponse("value = ")
#     return render(request, "home.html")


# def index2(request, val=0):
#     return HttpResponse("value = " + str(val))


# def viewbook(request, bookId):
#     book1 = {
#         "id": 123,
#         "title": "Continuous Delivery",
#         "author": "J. Humble and D. Farley",
#     }
#     book2 = {"id": 456, "title": "Secrets of Reverse Engineering", "author": "E. Eilam"}
#     targetBook = None
#     if book1["id"] == bookId:
#         targetBook = book1
#     elif book2["id"] == bookId:
#         targetBook = book2
#     else:
#         return redirect(home)
#     context = {"book": targetBook}
#     return render(request, "book.html", context)
