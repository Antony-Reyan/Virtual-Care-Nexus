
from django import forms
from .models import Patient,Doctor,Hospital

class PatientRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'age', 'gender', 'mobile_no', 'email','address' ,'password']

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")

        return confirm_password
    



class DoctorRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    doctor_id_proof = forms.FileField(
        required=True,
        widget=forms.ClearableFileInput(attrs={'accept': 'application/pdf'})
    )

    doctor_medical_proof = forms.FileField(
        required=True,
        widget=forms.ClearableFileInput(attrs={'accept': 'application/pdf'})
    )

    

    class Meta:
        model = Doctor
        fields = ['first_name', 'last_name', 'age', 'gender', 'specialization', 'email', 'mobile_number', 'address', 'doctor_id_proof', 'doctor_medical_proof', 'password']

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")

        return confirm_password

    def clean_doctor_id_proof(self):
        doctor_id_proof = self.cleaned_data['doctor_id_proof']
        # Implement any specific validation for the doctor_id_proof field if needed
        return doctor_id_proof

    def clean_doctor_medical_proof(self):
        doctor_medical_proof = self.cleaned_data['doctor_medical_proof']
        # Implement any specific validation for the doctor_medical_proof field if needed
        return doctor_medical_proof

    def clean_doctor_payment_image(self):
        doctor_payment_image = self.cleaned_data['doctor_payment_image']
        # Implement any specific validation for the doctor_payment_image field if needed
        return doctor_payment_image

 

class HospitalRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Hospital
        fields = ['hospital_name', 'mobile_number', 'email','address' ,'password','doctor_csv']
        doctor_csv= forms.FileField(
        required=True,
        widget=forms.ClearableFileInput(attrs={'accept': 'hospital_csv/'}))
    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        


from django import forms
from .models import Patient_hospital_request

class PatientHospitalAppointmentForm(forms.ModelForm):
    class Meta:
        model = Patient_hospital_request
        fields = ['req_patient_id', 'req_patient_password', 'req_hospital_id', 'reason', 'specialist', 'date_of_appointment']
        widgets = {
            'date_of_appointment': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['req_patient_password'].widget = forms.PasswordInput(attrs={'placeholder': 'Enter your password'})

from django import forms
from .models import Patient_doctor_request

class PatientDoctorAppointmentForm(forms.ModelForm):
    class Meta:
        model = Patient_doctor_request
        fields = ['req_patient_id', 'req_patient_password', 'req_doctor_id', 'reason', 'specialist', 'date_of_appointment']
        widgets = {
            'date_of_appointment': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['req_patient_password'].widget = forms.PasswordInput(attrs={'placeholder': 'Enter your password'})
#..........................................................................................................
from django import forms
from .models import Hospital_patient_Response

class PatientHospitalConfirmForm(forms.ModelForm):
    appointment_status_choices = [
        ('Confirm', 'Confirm')
    ]
    res_appointment_id=forms.CharField(max_length=10)
    authorizer_name = forms.CharField(max_length=100)
    token_number = forms.CharField(max_length=100)
    appointment_status = forms.ChoiceField(choices=appointment_status_choices)
    

    class Meta:
        model = Hospital_patient_Response
        fields = ['res_appointment_id','authorizer_name', 'token_number', 'appointment_status',]

class PatientHospitalCancelForm(forms.ModelForm):
    appointment_status_choices = [
        ('Cancel', 'Cancel')
    ]
    res_appointment_id=forms.CharField(max_length=10)
    authorizer_name = forms.CharField(max_length=100)
    cancel_reason = forms.Textarea()
    appointment_status = forms.ChoiceField(choices=appointment_status_choices)
    

    class Meta:
        model = Hospital_patient_Response
        fields = ['res_appointment_id','authorizer_name', 'cancel_reason', 'appointment_status',]


from django import forms
from .models import Doctor_patient_Response
from django import forms
from .models import Doctor_patient_Response

class PatientDoctorConfirmForm(forms.ModelForm):
    # Define choices for appointment status
    appointment_status_choices = [
        ('Confirm', 'Confirm'),
        ('Cancel', 'Cancel'),
    ]

    # Define form fields based on the model
    res_doc_appointment_id= forms.CharField(max_length=20, label='Appointment ID')
    appointment_status = forms.ChoiceField(choices=appointment_status_choices, label='Appointment Status')
    res_time_appointment = forms.TimeField(label='Appointment Time', widget=forms.TimeInput(attrs={'type': 'time'}))
    
    class Meta:
        model = Doctor_patient_Response
        fields = ['res_doc_appointment_id', 'appointment_status', 'res_time_appointment']
        

class PatientDoctorCancelForm(forms.ModelForm):
    appointment_status_choices = [
        ('Cancel', 'Cancel')
    ]
    res_appointment_id=forms.CharField(max_length=10)
   
    cancel_reason = forms.Textarea()
    appointment_status = forms.ChoiceField(choices=appointment_status_choices)
    

    class Meta:
        model = Doctor_patient_Response
        fields = ['res_appointment_id', 'cancel_reason', 'appointment_status',]


