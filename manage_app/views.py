from django.shortcuts import render
from .models import *
from .forms import BookForm
# Create your views here.



def index(req):
    if req.method == 'POST':
        new_book  = BookForm(req.POST, req.FILES)
        if new_book.is_valid():
            new_book.save()


    context = {
        'categorys':Category.objects.all(),
        'books': Book.objects.all(),
        'form':BookForm,
    }

    return render(req, 'pages/index.html',context)

def delete(req):
    return render(req, 'pages/delete.html')

def update(req):
    return render(req, 'pages/update.html')

def books(req):
    context = {
        'categorys':Category.objects.all(),
        'books': Book.objects.all(),
    }
    return render(req, 'pages/books.html',context)