from django.shortcuts import render
from django.http import HttpResponse

def Home(Request):
    return HttpResponse("Hello, welcome to the blog!")

def About(Request):
    return HttpResponse("This is the about page of the blog.")

# Create your views here.
