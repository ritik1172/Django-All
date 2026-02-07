from django.shortcuts import render
from datetime import datetime

# Create your views here.
class User:
    def __init__(self, name, age):
        self.name = name;
        self.age = age;

def home(request):
        context ={
            "name": "Anuj kumar",
            "age" : 25,
            "skills": ["Python", "django", "React"],
            "user": User("Kumar", 35),
            "blog": {
                "title": "Django template",
                "content": "This is content",
                "created_at": datetime(2026, 2, 7, 11, 22),
            },
            "empty_value": None,
        }
        return render(request, "blog/home.html", context)




