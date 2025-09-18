from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def studentsView(request):
    students_list = [
        {"name": "sai", "age": 20},
        {"name": "sai", "age": 20},
        {"name": "sai", "age": 20},
    ]
    return JsonResponse(students_list,safe=False)