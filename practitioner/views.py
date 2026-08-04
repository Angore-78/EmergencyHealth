from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
from django.views import View
from .models import Practitioner

def indexView(Httprequest):
    return render(HttpResponserequest, 'index.html')