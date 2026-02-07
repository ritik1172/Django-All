from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Blog Home Page!");

def about(request):
    a = 10;
    b = 30;
    c = a + b;
    return HttpResponse(f"Result is: {c}");