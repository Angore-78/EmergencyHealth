from django.auth.contrib.forms import UserCreationForm,UserChangeForm
from .models import Patient

class PatientCreationForm(UserCreationForm):
    class Meta:
        model = Patient
        fields = ('email','password',)

