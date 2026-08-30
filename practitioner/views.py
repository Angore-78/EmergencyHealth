from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
#from django.views import View
from rest_framework import generics
from .serializers import PractitionerSerializer
from .models import Practitioner

def indexView(Httprequest):
    return render(HttpResponse, 'index.html')

class PractitionerListView(generics.ListCreateAPIView):
    queryset=Practitioner.objects.all()
    serializer_class=PractitionerSerializer