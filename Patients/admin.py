from django.contrib import admin
from .models import Patient
from .forms import PatientForm

class PatientAdmin(admin.Admin):
    
admin.site.register(Patient)
