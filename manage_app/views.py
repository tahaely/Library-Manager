from django.shortcuts import render
from .models import *
# Create your views here.



def index(req):
    context = {
        'books': Book.objects.all(),
    }

    return render(req, 'pages/index.html',context)

def delete(req):
    return render(req, 'pages/delete.html')

def update(req):
    return render(req, 'pages/update.html')

def books(req):
    return render(req, 'pages/books.html')