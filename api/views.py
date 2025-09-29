from django.shortcuts import render
from django.http import JsonResponse
from students.models import Student

# Create your views here.
def studentsView(request):
    students_list = list(Student.objects.all().values())

    return JsonResponse(students_list,safe=False)