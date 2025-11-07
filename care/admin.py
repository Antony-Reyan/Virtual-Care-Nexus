from django.contrib import admin

# Register your models here.
from .models import Patient,Doctor,Hospital,Patient_hospital_request,Hospital_patient_Response,Doctor_patient_Response,Patient_doctor_request

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Hospital)
admin.site.register(Patient_hospital_request)
admin.site.register(Hospital_patient_Response)
admin.site.register(Patient_doctor_request)
admin.site.register(Doctor_patient_Response)
