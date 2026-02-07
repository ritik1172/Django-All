from django.shortcuts import render
from django.http import HttpResponse

def Home(Request):
    return HttpResponse("Hello, welcome to the shop!")

def Product(Request):
    return HttpResponse("This is the Product page of the shop.")
