from django.contrib import admin
from .models import Patient
from .forms import PatientCreationForm,PatientChangeForm


class PatientAdmin(admin.ModelAdmin):
    add_form = PatientCreationForm
    form = PatientChangeForm
    model = Patient
    list_display = ("email",)
    list_filter = ("email")
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Permissions", {"fields": ()}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email", "password1",
                   )}
        ),
    )
    search_fields = ("email",)
    ordering = ("email",)


admin.site.register(Patient)
