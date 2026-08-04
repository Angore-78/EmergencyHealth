from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from .models import Practitioner

class PractitionerCreationForm(UserCreationForm):
    class Meta:
        model = Practitioner
        fields = ('email','password',)


class PractitionerChangeForm(UserChangeForm):
    class Meta:
        model = Practitioner
        fields = ('email','password',)
