from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Post(request, post_id):
    return HttpResponse(f"This is post number {post_id}.")

def UserProfile(request, username):
    return HttpResponse(f"Profile page of user: {username}")

def ArticleByYear(request, year):
    return HttpResponse(f"Articles from the year: {year}")


# # Additional view using both year and month as parameters - path
# def Article_Detail(request, year, month):
#     return HttpResponse(f"Article Detail - Year: {year}, Month: {month}")

def Article_Detail(request, **kwargs):
    return HttpResponse(f"Article Detail with Kwargs - {kwargs}")