from django.db import models
from datetime import datetime
from django.core.exceptions import ObjectDoesNotExist
import pdb
from django.core.exceptions import ValidationError


# Create your models here.
SPECIALIST_CHOICES = [
        ('------', '------'),  # Default choice
        ('Cardiologist', 'Cardiologist'),
        ('Dermatologist', 'Dermatologist'),
        ('Endocrinologist', 'Endocrinologist'),
        ('Gastroenterologist', 'Gastroenterologist'),
        ('Neurologist', 'Neurologist'),
        ('Ophthalmologist', 'Ophthalmologist'),
        ('Orthopedist', 'Orthopedist'),
        ('Pediatrician', 'Pediatrician'),
        ('Psychiatrist', 'Psychiatrist'),
        ('Urologist', 'Urologist'),
        ('Allergist', 'Allergist'),
        ('Anesthesiologist', 'Anesthesiologist'),
        ('Oncologist', 'Oncologist'),
        ('Radiologist', 'Radiologist'),
        ('Rheumatologist', 'Rheumatologist'),
        ('Hematologist', 'Hematologist'),  # Additional choice
        ('Otolaryngologist', 'Otolaryngologist'),  # Additional choice
        ('Nephrologist', 'Nephrologist'),  # Additional choice
        ('Pulmonologist', 'Pulmonologist'),  # Additional choice
        ('Gynecologist', 'Gynecologist'),  # Additional choice
        ('Oncologic Surgeon', 'Oncologic Surgeon'),  # Additional choice
        ('Infectious Disease Specialist', 'Infectious Disease Specialist'),  # Additional choice
        ('Physical Therapist', 'Physical Therapist'),  # Additional choice
        # Add more choices as needed
    ]

# Create your models here.
class Patient(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    dob=models.CharField(max_length=10)
    mobile_no = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.TextField()
    age = models.PositiveIntegerField()
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    gender = models.CharField(max_length=8, choices=GENDER_CHOICES)
    password = models.CharField(max_length=100)  
    registration_date = models.DateTimeField(auto_now_add=True)
    patient_id = models.CharField(max_length=10, unique=True, editable=True,primary_key=True)

    def save(self, *args, **kwargs):
        # Generated patient_id 
        self.patient_id = generate_patient_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient_id}"




class  Doctor(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.PositiveIntegerField(default=00)
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    gender = models.CharField(max_length=8, choices=GENDER_CHOICES)
    specialization = models.CharField(max_length=100,choices=SPECIALIST_CHOICES)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    address = models.TextField()
    doctor_id = models.CharField(max_length=10, unique=True, editable=True,primary_key=True)
    doctor_id_proof = models.FileField(upload_to='doctor_id_proofs/')
    doctor_medical_proof = models.FileField(upload_to='doctor_medical_proofs/')
    doctor_payment_image = models.ImageField(upload_to='doctor_payment_images/')
    registration_date = models.DateTimeField(auto_now_add=True)
    password = models.CharField(max_length=100)  
    def save(self, *args, **kwargs):
        # Generated doctor_id 
        self.doctor_id = generate_doctor_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.doctor_id}"
    

class Hospital(models.Model):
    hospital_name = models.CharField(max_length=50)
    hospital_id = models.CharField(max_length=10, unique=True, primary_key=True, editable=False)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    address = models.TextField()
    hospital_location = models.CharField(max_length=80)
    registration_date = models.DateTimeField(auto_now_add=True)
    password = models.CharField(max_length=100)
    doctor_csv = models.FileField(upload_to='hospital_csv/', null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.hospital_id:
            self.hospital_id = generate_hospital_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.hospital_id
#...............................................................................................................................................................
class Patient_hospital_request(models.Model):
    req_patient_id = models.CharField(max_length=10, editable=True)
    req_patient_password = models.CharField(max_length=100)
    req_patient_name = models.CharField(max_length=50)
    req_patient_gender = models.CharField(max_length=50)
    req_patient_age = models.PositiveIntegerField(default=0)
    req_patient_mobile_number_01 = models.CharField(max_length=15)
    req_patient_email = models.EmailField()
    req_patient_address = models.TextField()
    req_hospital_id = models.CharField(max_length=10, editable=True)
    req_hospital_name = models.CharField(max_length=50)
    req_hospital_mobile_number = models.CharField(max_length=15)
    req_hospital_address = models.TextField()
    date_of_appointment = models.DateField()
    reason = models.TextField(default='regular')
    specialist = models.CharField(max_length=50, default="------",choices=SPECIALIST_CHOICES)
    req_appointment_date = models.DateTimeField(auto_now_add=True)
    req_appointment_id= models.CharField(max_length=20)
    
    def authenticate_patient(self,patient_id,password):
      
        try:
            patient = Patient.objects.get(patient_id=patient_id)
            if password == patient.password:
                return True
            else:
                print("Invalid password for the Patient.")
                return False
        except ObjectDoesNotExist:
            print(f"Patient with ID {patient_id} does not exist.")
            return False
    

    def clean(self):
        # Check if a request with the same req_patient_id and req_hospital_id already exists
        existing_request = Patient_hospital_request.objects.filter(
            req_patient_id=self.req_patient_id,
            req_hospital_id=self.req_hospital_id,
            req_appointment_id=self.req_appointment_id
        ).exists()

        if existing_request:
            raise ValidationError("Appointment request with this patient and hospital already exists.")

    def save(self, *args, **kwargs):
    # Correctly authenticate the patient based on patient_id and password
       
        patient_id = self.req_patient_id
        password = self.req_patient_password
        if self.authenticate_patient(patient_id, password):
            
            try:
                patient = Patient.objects.get(patient_id=patient_id)
                self.req_patient_name = f"{patient.first_name} {patient.last_name}"
                self.req_patient_gender = patient.gender
                self.req_patient_age = patient.age
                self.req_patient_mobile_number_01 = patient.mobile_no
                self.req_patient_mobile_number_02 = patient.mobile_no 
                self.req_patient_email = patient.email
                self.req_patient_address = patient.address
            except Patient.DoesNotExist:
                print(f"Patient with ID {patient_id} does not exist.")

            try:
                hospital = Hospital.objects.get(hospital_id=self.req_hospital_id)
                self.req_hospital_name = hospital.hospital_name
                self.req_hospital_mobile_number = hospital.mobile_number
                self.req_hospital_address = hospital.address
            except Hospital.DoesNotExist:
                print(f"Hospital with ID {self.req_hospital_id} does not exist.")

            self.full_clean()
            super().save(*args, **kwargs)
        else:
            print("Patient authentication failed. Appointment request not saved.")
#...............................................................................................................................................................

class Hospital_patient_Response(models.Model):
    res_hospital_id = models.CharField(max_length=10, default='000')
    res_hospital_name = models.CharField(max_length=50, null=True)
    res_patient_id = models.CharField(max_length=10, null=True)
    res_patient_name = models.CharField(max_length=50, null=True)
    res_patient_age = models.PositiveIntegerField(null=True)
    res_patient_gender = models.CharField(max_length=50, null=True)
    res_patient_email = models.EmailField(null=True)
    res_patient_phone_number = models.CharField(max_length=15, null=True)
    res_appointment_id=models.CharField(max_length=20)
    authorizer_name = models.CharField(max_length=100, blank=True, null=True)
    token_number = models.CharField(max_length=100, blank=True, null=True)
    cancel_reason = models.TextField(max_length=100,blank=True, null=True)
    appointment_choices = [
        ('Confirm', 'Confirm'),
        ('Cancel', 'Cancel'),
        ('-----','-----')
    ]
    appointment_status = models.CharField(max_length=8, choices=appointment_choices,default='-----')

    def save(self, *args, **kwargs):
        
        x=self.res_appointment_id 

        if self.res_appointment_id:
            try:
                # Fetch the associated Patient_hospital_request object
                request = Patient_hospital_request.objects.get(req_appointment_id=self.res_appointment_id)

                # Populate fields from the associated request
                self.res_patient_id = request.req_patient_id
                self.res_patient_name = request.req_patient_name
                self.res_patient_age = request.req_patient_age
                self.res_patient_gender = request.req_patient_gender
                self.res_patient_email = request.req_patient_email
                self.res_patient_phone_number = request.req_patient_mobile_number_01
                self.res_hospital_id=request.req_hospital_id

            except Patient_hospital_request.DoesNotExist:
                # If the associated request doesn't exist, handle the exception
                raise ValueError("Patient_hospital_request does not exist for this Hospital_patient_Response.")

        # Call the parent class save method to save the object
        super().save(*args, **kwargs)

#.....................................................................................................................................................................

class Patient_doctor_request(models.Model):
    req_patient_id = models.CharField(max_length=10, editable=True)
    req_patient_password = models.CharField(max_length=100,default="*****")
    req_patient_name = models.CharField(max_length=50)
    req_patient_gender = models.CharField(max_length=50)
    req_patient_age = models.PositiveIntegerField(default=0)
    req_patient_mobile_number_01 = models.CharField(max_length=15)
    req_patient_email = models.EmailField( default='example@gmail.com')
    req_patient_address = models.TextField()
    req_doctor_id = models.CharField(max_length=10, editable=True)
    req_doctor_name = models.CharField(max_length=50)
    req_doctor_email=models.EmailField( default='example@gmail.com')
    req_doctor_mobile_number = models.CharField(max_length=15)
    req_doctor_phone_number = models.TextField(max_length=20,default=000)
    date_of_appointment = models.DateField()
    reason = models.TextField(default='regular')
    specialist = models.CharField(max_length=50,choices=SPECIALIST_CHOICES)
    req_doc_appointment_date = models.DateTimeField(auto_now_add=True)
    req_doc_appointment_id= models.CharField(max_length=20)
    
    def authenticate_patient(self,patient_id,password):
      
        try:
            patient = Patient.objects.get(patient_id=patient_id)
            if password == patient.password:
                return True
            else:
                print("Invalid password for the Patient.")
                return False
        except ObjectDoesNotExist:
            print(f"Patient with ID {patient_id} does not exist.")
            return False
    

    def clean(self):
        # Check if a request with the same req_patient_id and req_doctor_id already exists
        existing_request = Patient_doctor_request.objects.filter(
            req_patient_id=self.req_patient_id,
            req_doctor_id=self.req_doctor_id,
            req_doc_appointment_id=self.req_doc_appointment_id
        ).exists()

        if existing_request:
            raise ValidationError("Appointment request with this patient and doctor already exists.")

    def save(self, *args, **kwargs):
    # Correctly authenticate the patient based on patient_id and password
       
        patient_id = self.req_patient_id
        password = self.req_patient_password
        if self.authenticate_patient(patient_id, password):
            
            try:
                patient = Patient.objects.get(patient_id=patient_id)
                self.req_patient_name = f"{patient.first_name} {patient.last_name}"
                self.req_patient_gender = patient.gender
                self.req_patient_age = patient.age
                self.req_patient_mobile_number_01 = patient.mobile_no
                self.req_patient_mobile_number_02 = patient.mobile_no 
                self.req_patient_email = patient.email
                self.req_patient_address = patient.address
            except Patient.DoesNotExist:
                print(f"Patient with ID {patient_id} does not exist.")

            try:
                doctor = Doctor.objects.get(doctor_id=self.req_doctor_id)
                self.req_doctor_name = doctor.first_name + doctor.last_name
                self.req_doctor_mobile_number = doctor.mobile_number
                self.req_doctor_address = doctor.address
                self.req_doctor_email=doctor.email
            except doctor.DoesNotExist:
                print(f"Doctor with ID {self.req_doctor_id} does not exist.")

            self.full_clean()
            super().save(*args, **kwargs)
        else:
            print("Patient authentication failed. Appointment request not saved.")
#..............................................................................................................................................................................

from django.db import models
from .models import Patient_doctor_request  # Import related model if needed

class Doctor_patient_Response(models.Model):
    res_doctor_id = models.CharField(max_length=10, default='000')
    res_doctor_name = models.CharField(max_length=50, null=True)
    res_patient_id = models.CharField(max_length=10, null=True)
    res_patient_name = models.CharField(max_length=50, null=True)
    res_patient_email = models.EmailField(null=True)
    res_patient_phone_number = models.CharField(max_length=15, null=True)
    res_doctor_email = models.EmailField(null=True)
    res_doctor_phone_number = models.CharField(max_length=15, null=True)
    res_doc_appointment_id = models.CharField(max_length=20)
    cancel_reason = models.TextField(max_length=100, blank=True, null=True)
    res_doc_appointment_id=models.CharField(max_length=10)
    appointment_choices = [
        ('Confirm', 'Confirm'),
        ('Cancel', 'Cancel'),
    ]
    appointment_status = models.CharField(max_length=8, choices=appointment_choices)
    res_time_appointment = models.TimeField(null=True) 
    patient_con_cancel = models.CharField(max_length=50)
    jitsi_link = models.URLField(max_length=300, default='none')
    prescription= models.FileField(upload_to='prescription/')
    def save(self, *args, **kwargs):
        
        x=self.res_doc_appointment_id
        if self.res_doc_appointment_id:
            
            try:
                # Fetch the associated Patient_doctor_request object
                request = Patient_doctor_request.objects.get(req_doc_appointment_id=self.res_doc_appointment_id)

                # Populate fields from the associated request
                self.res_patient_id = request.req_patient_id
                self.res_patient_name = request.req_patient_name
                self.res_doctor_email = request.req_doctor_email
                self.res_doctor_phone_number = request.req_doctor_mobile_number
                self.res_patient_email = request.req_patient_email
                self.res_patient_phone_number = request.req_patient_mobile_number_01
                self.res_doctor_id = request.req_doctor_id 
                self.res_doctor_name = request.req_doctor_name                
                

            except Patient_doctor_request.DoesNotExist:
                # If the associated request doesn't exist, handle the exception
                raise ValueError("Patient_doctor_request does not exist for this Doctor_patient_Response.")

        # Call the parent class save method to save the object
        super().save(*args, **kwargs)


#.......................................................................................................................................................


#...............................................................................................................................................................
# id generator
def generate_patient_id():
    #here latest_patient is a variable to store and order the id by registration_date
    latest_patient = Patient.objects.order_by('-registration_date').first()
    if latest_patient:
        current_id = int(latest_patient.patient_id[5:]) + 1
        return f'vcnpt{current_id:03d}'
    else:
        return 'vcnpt001'
    

def generate_doctor_id():
    # here latest_doctor is a variable to store and order the id by registration_date
    latest_doctor = Doctor.objects.order_by('-registration_date').first()

    if latest_doctor:
        current_id = int(latest_doctor.doctor_id[6:]) + 1
        return f'vcndoc{current_id:03d}'
    else:
        return 'vcndoc001'

    
def generate_hospital_id():
    # here latest_doctor is a variable to store and order the id by registration_date
    latest_hospital = Hospital.objects.order_by('-registration_date').first()

    if latest_hospital:
        current_id = int(latest_hospital.hospital_id[6:]) + 1
        return f'vcnhos{current_id:03d}'
    else:
        return 'vcnhos001'


def generate_appointment_id():
    
    latest_appointment = Patient_hospital_request.objects.order_by('-req_appointment_date').first()

    if latest_appointment and latest_appointment.req_appointment_id.startswith('vcnapp'):
        try:
            current_id = int(latest_appointment.req_appointment_id[6:]) + 1
        except (ValueError, IndexError):
            # Handle cases where req_appointment_id is invalid or cannot be parsed
            current_id = 1
    else:
        current_id = 1

    return f'vcnapp{current_id:03d}'


def generate_doc_appointment_id():

    latest_appointment = Patient_doctor_request.objects.order_by('-req_doc_appointment_date').first()

    if latest_appointment and latest_appointment.req_doc_appointment_id.startswith('vcnapp'):
        try:
            current_id = int(latest_appointment.req_doc_appointment_id[6:]) + 1
        except (ValueError, IndexError):
            # Handle cases where req_appointment_id is invalid or cannot be parsed
            current_id = 1
    else:
        current_id = 1

    return f'vcnapp{current_id:03d}'
