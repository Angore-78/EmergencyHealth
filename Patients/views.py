from django.shortcuts import render
from .models import Patient
from django.http import HttpResponse

def Base(HttpRequest):
    return render(HttpRequest,'Patients/base.html')