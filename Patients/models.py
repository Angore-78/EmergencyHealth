from django.db import models

from django.contrib.auth.models import AbstractBaseUser,BaseUserManager,PermissionsMixin

from pygments.lexers import get_all_lexers
from pygments.styles import get_all_styles

LEXERS=[item for item in get_all_lexers()if item[1]]
LANGUAGE_CHOICES=sorted([(item[1][0],item[0])for item in LEXERS])
STYLE_CHOICES = sorted([(item, item) for item in get_all_styles()])

class UserManager(BaseUserManager):
	def _create_base_user(self,email,password,**extra):
		if not email:
			raise ValueError("Kindly put your email\nIt's a REQUIRED FIELD")
		email=self.normalize_email(email)
		user=self.model(email=email)
		user.set_password(password)
		user.save(using=self._db)
		return user
	def create_user(self,email,password=None, **etra):
		extra.setdefault("is_staff",False)
		extra.setdefault("is_superuser",False)
		extra["role"]=User.Role.PATIENT
		return self_create_base_user(email,password,**extra)

class User(AbstractBaseUser,PermissionsMixin):
	class Role(models.TextChoices):
		PATIENT="patient", "Patient"
		PRACTITIONER="practitioner", "Practitioner"
	
	email=models.EmailField(unique=True,max_length=40)
	first_name=models.CharField(max_length=20)
	last_name=models.CharField(max_length=30)
	phone=models.CharField(max_length=10,unique=True)
	latitude=models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
	longitude=models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
	address=models.TextField(blank=True)
	
	USERNAME_FIELD  = "email"            # login with email, not username
	REQUIRED_FIELDS = ["first_name", "last_name", "phone"]
