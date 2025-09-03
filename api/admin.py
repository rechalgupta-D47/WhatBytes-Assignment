from django.contrib import admin
from .models import Patient, Doctor, PatientDoctorMapping

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id','name','age','gender','owner','created_at')
    search_fields = ('name','owner__username')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id','name','specialization','email','creator','created_at')
    search_fields = ('name','email','specialization')

@admin.register(PatientDoctorMapping)
class MappingAdmin(admin.ModelAdmin):
    list_display = ('id','patient','doctor','created_at')
    list_filter = ('doctor__specialization',)
