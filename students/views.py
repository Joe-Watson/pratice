from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def students(request):
    students_list = [
        {"name": "sai", "age": 20},
        {"name": "sai", "age": 20},
        {"name": "sai", "age": 20},
    ]
    return HttpResponse(students_list)
