from django.urls import path 
from .views import indexView,PractitionerListView


urlpatterns= [
    path('',indexView,name='index'),
    path('users/',PractitionerListView.as_view(),name='practitioner-list'),
]

