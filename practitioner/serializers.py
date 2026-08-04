from rest_framework import serializers
from .models import practitioner

class PractitionerSeriolizer(serializers.ModelSerializer):
    class Meta:
        model = practitioner
        fields = '__all__'
        