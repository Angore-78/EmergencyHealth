from django.db import models

from django.contrib.auth.models import AbstractBaseUser,BaseUserManager,PermissionsMixin

class UserManager(BaseUserManager):
	def _create_base_user(self,email,password,**extra):
		if not email:
			raise ValueError("email Number is required")
		email=self.normalize_email(email)
		user=self.model(email=email,**extra)
		user.set_password(password)
		user.save(using=self._db)
		return user

	def create_user(self,email,password,**extra):
		extra.setdefault("is_staff",False)
		extra.setdefault("is_superuser",False)
		return self._create_base_user(email,password,**extra)
	def create_superuser(self,email,password,**extra):
		extra.setdefault("is_staff",True)
		extra.setdefault("is_superuser",True)
		extra.setdefault("role",User.Role.Practitioner)
		if not extra["is_staff"]:
			raise ValueError("Superuser must have is_staff==True")
		if not extra["is_superuser"]:
			raise ValueError("Superuser must be superuser!")
		return self._create_base_user(email,password,**extra)


class User(AbstractBaseUser,PermissionsMixin):

	groups = models.ManyToManyField(
        'auth.Group',
        related_name='practitioner_users',
        blank=True,)
#Get permissions for the custom user app
	user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='practitioner_users',
        blank=True,)

	class Role(models.TextChoices):
		PRACTITIONER ="practitioner","Practitioner"
		PATIENT="patient","Patient"
	email=models.EmailField(unique=True)
	FName=models.CharField(max_length=20)
	LName=models.CharField(max_length=20)
	phone=models.CharField(max_length=12,help_text="Phone numbers must have up to 12 with country code")
	role=models.CharField(max_length=15,choices=Role.choices,default=Role.PATIENT)
	latitude=models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
	longitude=models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
#Considering introducing an address parameter for the user model
	 
	is_active=models.BooleanField(default=True)
	is_staff=models.BooleanField(default=False)
	
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	
	USERNAME_FIELD="email"
	REQUIRED_FIELD=["FName","LName","phone"]
	
	objects=UserManager()
	
	@property
	def full_name(self):
		return f"{self.FName} {self.LName}"

	def __str__(self):
		return f"{self.full_name} <{self.email}>"
 
	@property
	def is_practitioner(self):
		return self.role==self.Role.PRACTITIONER

class PractitionerManager(UserManager):
	def create_practitioner(self,email,password,**extra):
		extra.setdefault("is_staff",True)
		extra.setdefault("is_superuser",False)
		extra["role"]=User.Role.PRACTITIONER
		return self._create_base_user(email,password,**extra)

	def create_superuser(self,email,password,**extra):
		extra.setdefault("is_staff",True)
		extra.setdefault("is_superuser",True)
		extra["role"]=User.Role.PRACTITIONER
		if not ["is_staff"] or not ["is_superuser"]:
			raise ValueError("Practitioner superuser should have 'is_staff' and 'is_superuser' as True")
		return self._create_base_user(email,password,**extra)


class Practitioner(User):
	DESIGNATION_CHOICES=[
		("doctor","Doctor"),("paramedic", "Paramedic"), ("nurse", "Nurse"), ("admin", "System Adminstrator"), ("dipatcher", "Emergency dispatcher")]
	designation=models.CharField(max_length=15,choices=DESIGNATION_CHOICES)
	liscence=models.CharField(max_length=30,unique=True,null=True,blank=True)
# Create Emergency app with hospital model-entity
#hospital=models.ForeignKey("emergencies.Hospital",on_delete=models.SET_NULL, null=True, related_name="practitioners",)

	objects=PractitionerManager()

	def save(self,*args,**kwargs):
		self.role=User.Role.PRACTITIONER
		self.is_staff=True
		super().save(*args,**kwargs)
