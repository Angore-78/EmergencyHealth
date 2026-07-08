from django.db import models

from practitioner.models import User, UserManager
#from pygments.lexers import get_all_lexers
#from pygments.styles import get_all_styles

#LEXERS=[item for item in get_all_lexers()if item[1]]
#LANGUAGE_CHOICES=sorted([(item[1][0],item[0])for item in LEXERS])
#STYLE_CHOICES = sorted([(item, item) for item in get_all_styles()])

class PatientManager(UserManager):
	def create_patient(self,email,password=None,**extra):
		extra.setdefault("is_staff",False)
		extra.setdefault("is_superuser",False)
		extra["role"]=User.Role.PATIENT
		return self_create_base_user(email,password,**extra)

class Patient(User):
	dateOfBirth=models.DateField(null=True,blank=True)
	phone1=models.CharField(max_length=15,help_text="Phone numbers have 12 characters at most!",blank=True)
	phone2=models.CharField(max_length=15,help_text="Phone numbers have 12 characters at most!",blank=True)
	nationalId=models.CharField(max_length=12,blank=True,null=True,unique=True)

	registered_by = models.ForeignKey(
        "practitioner.Practitioner",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="registered_patients",
        help_text="Practitioner who created/manages this patient record.", )
	objects=PatientManager()


	def save(self,*args,**kwargs):
		self.role=User.Role.PATIENT
		super().save(*args,**kwargs)
