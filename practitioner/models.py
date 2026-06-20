from django.db import models

from django.contrib.auth.models import AbstractBaseUser,BaseUserManager,BaseUser

class UserManager(BaseUserManager):
	def _create_base_user(self,email,password,**extra):
		if not email:
			raise ValueError("email Number is required")
		email=self.normalize_email(email)
		user=self.model(email=email,**extra)
		user.set_password(password)
		user.save(using=self._db)
		return user

	def create_user(self,email,password,phone,**extra):
		extra.setdefault("is_staff",False)
		extra.setdefault("is_superuser",False)
		return self._create_base_user(email,password,phone,
