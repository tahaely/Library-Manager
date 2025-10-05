from django.shortcuts import render, redirect
from .models import *
from .forms import BookForm, CategoryForm
# Create your views here.



def index(req):
    if req.method == 'POST':

        new_book  = BookForm(req.POST, req.FILES)
        new_category = CategoryForm(req.POST)

        if new_book.is_valid():
            new_book.save()
        
        if new_category.is_valid():
            new_category.save()


    context = {
        'categorys':Category.objects.all(),
        'books': Book.objects.all(),
        'form':BookForm,
        'form_category':CategoryForm,
        'all_books':Book.objects.filter(active=True).count(),
        'books_availble':Book.objects.filter(status='availble').count(),
        'books_sold':Book.objects.filter(status='sold').count(),
        'books_rental':Book.objects.filter(status='rental').count(),
    }

    return render(req, 'pages/index.html',context)

def delete(req, id):
    delete_book = Book.objects.get(id=id)
    if req.method == 'POST':
        delete_book.delete()
        return redirect('/')

    return render(req, 'pages/delete.html')

def update(req, id):
    book_id = Book.objects.get(id=id)
    if req.method == 'POST':
        edit_book = BookForm(req.POST, req.FILES, instance=book_id)
        if edit_book.is_valid():
            edit_book.save()
            return redirect('/')
    else:
        edit_book = BookForm(instance=book_id)
    context = {
        'form': edit_book,
    }
    return render(req, 'pages/update.html', context)


def books(req):
    context = {
        'categorys':Category.objects.all(),
        'books': Book.objects.all(),
    }
    return render(req, 'pages/books.html',context)