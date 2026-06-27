from django.contrib.auth.backends import BaseBackends
from .models import Practitioner

class PractitionerAuthenticationbackend(Practitioner):
	def authenticate(self,requests,username=None,password=None,**kwargs):
		try:
			admin=Practitioner.objects.get(username=username)
			if admin.check_password(password):
				return admin
		except Practitioner.DoesNotExist:
			return None 

	def get_user(self,user_id):
		try:
			return Practitioner.objects.get(pk=user_id)
		except Practitioner.DoeasNotExist:
			return None
