"""
URL configuration for vcn project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from care import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home,name='home'),
    path('about_us',views.about_us,name='aboutus'),
    #login page
    path('login',views.login,name='login'),
    #registration page
        #patient
    path('patient_login', views.patient_login, name='patient_login'),
    path('patient_registration',views.patient_registration,name="patient_registration"),
    path('patient_register_success', views.patient_register_success, name='patient_register_success'),
    path('patient_profile',views.patient_profile, name='patient_profile'),
    path('patient_doctor_list',views.patient_doctor_list,name='patient_doctor_list'),
    path('patient_hospital_list',views.patient_hospital_list,name='patient_hospital_list'),
    path('hospital_list',views.hospital_list,name='hospital_list'),
        #doctor
    path('doctor_login',views.doctor_login,name='doctor_login'),
    path('doctor_registration',views.doctor_registration,name='doctor_registration'),
    path('doctor_register_success', views.doctor_register_success, name='doctor_register_success'),
    path('doctor_profile',views.doctor_profile,name='doctor_profile'),
    path('doctor_inbox/', views.doctor_inbox, name='doctor_inbox'),
    path('doctor_list',views.doctor_list,name='doctor_list'),
        #hospital
    path('hospital_login',views.hospital_login,name='hospital_login'),
    path('hospital_registration',views.hospital_registration,name='hospital_registration'),
    path('hospital_register_success', views.hospital_register_success, name='hospital_register_success'),
    path('hospital_profile',views.hospital_profile,name='hospital_profile'),
    path('hospital_inbox',views.hospital_inbox,name='hospital_inbox'),
    path('patient_hospital_list',views.patient_hospital_list,name='patient_hospital_list'),
        #patient request
        #hospital
    path('patient_hospital_appointment/', views.patient_hospital_appointment, name='patient_hospital_appointment'),
    path('patient_hospital_confirm',views.hospital_confirm_appointment,name='hospital_confirm_appointment'),
    path('patient_hospital_cancel',views.hospital_cancel_appointment,name='hospital_cancel_appointment'),
        #doctor
    path('patient_doctor_appointment/', views.patient_doctor_appointment, name='patient_doctor_appointment'),
    path('patient_doctor_confirm',views.doctor_confirm_appointment,name='doctor_confirm_appointment'),
    path('patient_doctor_cancel',views.doctor_cancel_appointment,name='doctor_cancel_appointment'),
    
    path('patient_hospital_appointment_history',views.patient_hospital_appointment_history,name='patient_hospital_appointment_history'),

    path('download_pdf/', views.download_appointment_history_pdf, name='download_pdf'),
    path('patient_doctor_appointment_history',views.patient_doctor_appointment_history,name='patient_doctor_appointment_history'),
    path('confirm_appointment/',views.confirm_appointment, name='confirm_appointment'),
    path('patient_doctor_appointment_response/',views.patient_doctor_appointment_response,name='patient_doctor_appointment_response'),
]
