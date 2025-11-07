# Create your views here.
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from .forms import PatientRegistrationForm,DoctorRegistrationForm,HospitalRegistrationForm,PatientHospitalAppointmentForm,PatientDoctorAppointmentForm
from .models import Patient,Doctor,Hospital,Patient_hospital_request,Patient_doctor_request,Doctor_patient_Response
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
import datetime
from .utils import generate_patient_id,generate_doctor_id,generate_hospital_id,generate_appointment_id,generate_doc_appointment_id
# Create your views here.
#...............................................................................................................................................................
#home page
def home(request):
    return render(request, 'basics/home.html')
# about us
def about_us(request):
    return render(request, 'basics/about_us.html')

#...............................................................................................................................................................

#login page
def login(request):
    return render(request, 'login/login.html')

def doctor_login(request):
    return render(request,'login/doctor_login.html')

def patient_login_view(request):
    return render(request,'login/patient_login.html')

def hospital_login(request):
    return render(request,'login/hospital_login.html')
#success page:
def patient_register_success(request):
    return render(request,'login/patient_register_success.html')

def doctor_register_success(request):
    return render(request,'login/doctor_register_success.html')

def hospital_register_success(request):
    return render(request,'login/hospital_register_success.html')
#...............................................................................................................................................................

# registration pages
    #patient registration
def patient_registration(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            patient = form.save(commit=False)
            patient.patient_id = generate_patient_id()
            patient.registration_date = datetime.datetime.now()  # Store the current date and time
            patient.save()
            return render(request, 'login/patient_register_success.html', {'patient': patient})  
    else:
        form = PatientRegistrationForm()

    return render(request, 'login/patient_registration_form.html', {'form': form})

    #doctor registration
def doctor_registration(request):
    
    if request.method == 'POST':
        form = DoctorRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            doctor = form.save(commit=False)
            
            doctor.doctor_id = generate_doctor_id()
            doctor.registration_date = datetime.datetime.now()
            doctor.save()

            return render(request, 'login/doctor_register_success.html',{'doctor': doctor})  
    else:
        form = DoctorRegistrationForm()

    return render(request, 'login/doctor_registration_form.html', {'form': form})


    #hospital
def hospital_registration(request):
    if request.method == 'POST':
        form = HospitalRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            hospital = form.save(commit=False)
            
            hospital.hospital_id = generate_hospital_id()
            hospital.registration_date = datetime.datetime.now()
            hospital.save()

            return render(request, 'login/hospital_register_success.html',{'hospital': hospital})  
    else:
        form = HospitalRegistrationForm()

    return render(request, 'login/hospital_registration_form.html', {'form': form})

#...............................................................................................................................................................

#login page
import pdb
    #patient login page
def patient_login(request):
    
    if request.method == 'POST':
         
        patient_id = request.POST.get('patient_id')
        password = request.POST.get('password')
        
        if Patient.objects.filter(patient_id=patient_id, password=password).exists():
            # Retrieve Patient object
            user = Patient.objects.get(patient_id=patient_id)

            # Set the user ID in the session
            request.session['user_id'] = user.patient_id

            # Redirect to patient_profile if authentication is successful
            return redirect('patient_profile')
        else:
            # Authentication failed
            return render(request, 'login/patient_login.html', {'error': 'Invalid login credentials'})

    return render(request, 'login/patient_login.html')


    #doctor login page
def doctor_login(request):
    if request.method == 'POST':
         
        doctor_id = request.POST.get('doctor_id')
        password = request.POST.get('password')
        if Doctor.objects.filter(doctor_id=doctor_id, password=password).exists():
            user = Doctor.objects.get(doctor_id=doctor_id)
            request.session['user_id'] = user.doctor_id
            return redirect('doctor_profile')
        else:
            return render(request, 'login/doctor_login.html', {'error': 'Invalid login credentials'})

    return render(request, 'login/doctor_login.html')


    #hospital login page
def hospital_login(request):
    if request.method == 'POST':
         
        hospital_id = request.POST.get('hospital_id')
        password = request.POST.get('password')
        if Hospital.objects.filter(hospital_id=hospital_id, password=password).exists():
            user = Hospital.objects.get(hospital_id=hospital_id)
            request.session['user_id'] = user.hospital_id
            return redirect('hospital_profile')
        else:
            return render(request, 'login/hospital_login.html', {'error': 'Invalid login credentials'})

    return render(request, 'login/hospital_login.html')

#...............................................................................................................................................................

# profile page:

    # patient profile page
@login_required
def patient_profile(request):
    patient_id = request.session.get('user_id')
    patient = Patient.objects.get(pk=patient_id) 
    return render(request, 'profile/patient_profile.html', {'patient': patient})
    
    #doctor profile page 
@login_required
def doctor_profile(request):
    doctor_id = request.session.get('user_id')
    doctor = Doctor.objects.get(pk=doctor_id)  
  
    return render(request, 'profile/doctor_profile.html', {'doctor': doctor})
    #hospital profile page 
@login_required
def hospital_profile(request):
    
    hospital_id = request.session.get('user_id')
    hospital = Hospital.objects.get(pk=hospital_id)  
    
    patient_requests = Patient_hospital_request.objects.filter(req_hospital_id=hospital_id)
    hospital_response=Hospital_patient_Response.objects.filter(res_hospital_id=hospital_id)
    if patient_requests.exists():
        return render(request, 'profile/hospital_profile.html', {'hospital': hospital, 'patient_requests': patient_requests,'hospital_response': hospital_response})
    else:
        return render(request, 'profile/hospital_profile.html', {'hospital': hospital})

#...............................................................................................................................................................




#...............................................................................................................................................................

#patient request 

#patient to hospital

import pdb
from django.shortcuts import redirect

def patient_hospital_appointment(request):
    # Check if the request method is POST
    if request.method == 'POST':
        # Initialize the form with the POST data
        form = PatientHospitalAppointmentForm(request.POST)
        # Validate the form
        if form.is_valid():
            appointment_req = form.save(commit=False)
            appointment_req.req_appointment_id = generate_appointment_id()
            appointment_req.req_appointment_date = datetime.datetime.now()
            # Save the form data as a new Patient_hospital_request instance
            form.save()
            # Add a success message
            messages.success(request, 'Appointment submitted successfully.')
            # Redirect the user to the patient profile page
            return render(request,'profile/patient_profile.html')
    else:
        # If the request method is not POST, initialize a new form instance
        form = PatientHospitalAppointmentForm()

    # Render the form in the template
    return render(request, 'appointment_request/patient_hospital_appointment_form.html', {'form': form})

#...............................................................................................................................................................

#patient to doctor 


import pdb
from django.shortcuts import redirect

def patient_doctor_appointment(request):
    
    # Check if the request method is POST
    if request.method == 'POST':
        # Initialize the form with the POST data
        form = PatientDoctorAppointmentForm(request.POST)
        # Validate the form
        if form.is_valid():
            appointment_doc_req = form.save(commit=False)
            appointment_doc_req.req_doc_appointment_id = generate_doc_appointment_id()
            appointment_doc_req.req_doc_appointment_date = datetime.datetime.now()
            # Save the form data as a new Patient_doctor_request instance
            form.save()
            # Add a success message
            messages.success(request, 'Appointment submitted successfully.')
            # Redirect the user to the patient profile page
            return render(request,'profile/patient_profile.html')
    else:
        # If the request method is not POST, initialize a new form instance
        form = PatientDoctorAppointmentForm()

    # Render the form in the template
    return render(request, 'appointment_request/patient_doctor_appointment_form.html', {'form': form})
#..........................................................................................................................................................
from django.shortcuts import render, redirect
from .forms import PatientHospitalConfirmForm,PatientHospitalCancelForm

def hospital_confirm_appointment(request):
    if request.method == 'POST':
        form = PatientHospitalConfirmForm(request.POST)
        if form.is_valid():
            # Process the valid form data
            form.save()  # Save the form data to create a new Hospital_patient_Response instance

            # Redirect to a success page or render a template
            return redirect('hospital_profile')

    else:
        form = PatientHospitalConfirmForm()

    return render(request, 'appointment_response/patient_hospital_confirm.html', {'form': form})


def hospital_cancel_appointment(request):
    if request.method == 'POST':
        form = PatientHospitalCancelForm(request.POST)
        if form.is_valid():
            # Process the valid form data
            form.save()  # Save the form data to create a new Hospital_patient_Response instance
            print("appointment canceled")
            # Redirect to a success page or render a template
            return redirect('hospital_profile')

    else:
        form = PatientHospitalCancelForm()

    return render(request, 'appointment_response/patient_hospital_cancel.html', {'form': form})


from django.shortcuts import render, redirect
from .forms import PatientDoctorConfirmForm,PatientDoctorCancelForm

def doctor_confirm_appointment(request):
    if request.method == 'POST':
        form = PatientDoctorConfirmForm(request.POST)
        if form.is_valid():
            form.save()

            # Redirect to a success page or render a template
            return redirect('doctor_profile')  # Replace 'doctor_profile' with your desired URL name
    else:
        form = PatientDoctorConfirmForm()

    return render(request, 'appointment_response/patient_doctor_confirm.html', {'form': form})


def doctor_cancel_appointment(request):
    if request.method == 'POST':
        form = PatientDoctorCancelForm(request.POST)
        if form.is_valid():
            # Process the valid form data
            form.save()  # Save the form data to create a new Doctor_patient_Response instance
            print("appointment canceled")
            # Redirect to a success page or render a template
            return redirect('doctor_profile')

    else:
        form = PatientDoctorCancelForm()

    return render(request, 'appointment_response/patient_doctor_cancel.html', {'form': form})

#......................................none........................................................................

from django.shortcuts import render, HttpResponse
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.conf import settings
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from .models import Hospital_patient_Response, Patient_hospital_request
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from io import BytesIO

def generate_appointment_history_pdf(latest_appointment, req_date):
    # Create BytesIO buffer to store PDF content
    buffer = BytesIO()

    # Create a new PDF document
    pdf = canvas.Canvas(buffer, pagesize=letter)

    # Define card dimensions and styling
    card_width = 500
    card_height = 300
    card_margin = 0.5 * inch
    title_bar_height = 40
    title_bar_color = HexColor('#007bff')  # Title bar color (Bootstrap blue)

    # Draw the card with rounded corners
    pdf.setFillColorRGB(1, 1, 1)  # White background
    pdf.roundRect(card_margin, card_margin, card_width, card_height, 10, fill=1)

    # Draw the title bar
    pdf.setFillColor(title_bar_color)
    pdf.roundRect(card_margin, card_margin + card_height - title_bar_height,
                  card_width, title_bar_height, 10, fill=1)

    # Write title text
    pdf.setFont("Helvetica-Bold", 16)
    pdf.setFillColor ( HexColor('#ffffff'))  # White text color
    pdf.drawCentredString(card_width / 2, card_margin + card_height - title_bar_height / 2, "Appointment History")

    # Write appointment details
    pdf.setFont("Helvetica", 12)
    text_margin = 0.75 * inch  # Margin for text content
    text_start_y = card_margin + card_height - title_bar_height - 30  # Start y-coordinate for text

    pdf.setFillColor(HexColor('#333333'))  # Dark gray text color
    pdf.drawString(card_margin + text_margin, text_start_y, f"Patient ID: {latest_appointment.res_patient_id}")
    pdf.drawString(card_margin + text_margin, text_start_y - 20, f"Patient Name: {latest_appointment.res_patient_name}")
    pdf.drawString(card_margin + text_margin, text_start_y - 40, f"Appointment ID: {latest_appointment.res_appointment_id}")
    pdf.drawString(card_margin + text_margin, text_start_y - 60, f"Authorizer Name: {latest_appointment.authorizer_name}")
    pdf.drawString(card_margin + text_margin, text_start_y - 80, f"Token Number: {latest_appointment.token_number}")
    pdf.drawString(card_margin + text_margin, text_start_y - 100, f"Appointment Date: {req_date.date_of_appointment}")
    pdf.drawString(card_margin + text_margin, text_start_y - 120, f"Appointment Status: {latest_appointment.get_appointment_status_display()}")

    # Close the PDF document
    pdf.save()

    # Get PDF content from buffer
    pdf_content = buffer.getvalue()
    buffer.close()

    return pdf_content

def patient_hospital_appointment_history(request):
    try:
        # Get the patient_id from the session (assuming 'user_id' is stored in the session)
        patient_id = request.session.get('user_id')

        # Check if patient_id is present in the session
        if not patient_id:
            return HttpResponse("User ID not found in session.")

        # Query the latest appointment for the given patient_id
        latest_appointment = Hospital_patient_Response.objects.filter(res_patient_id=patient_id).order_by('-id').first()

        # Query the latest request date for the given patient_id (assuming Patient_hospital_request is your model)
        req_date = Patient_hospital_request.objects.filter(req_patient_id=patient_id).order_by('-id').first()

        if latest_appointment and req_date:
            # Render the HTML template for the appointment history
            context = {
                'latest_appointment': latest_appointment,
                'req_date': req_date,
            }
            return render(request, 'appointment_history/patient_hospital_appointment_history.html', context)
        else:
            # Handle case where no appointment history found
            return HttpResponse("No appointment history found for this patient.")

    except Exception as e:
        # Handle any other exceptions (e.g., database errors)
        return HttpResponse(f"Error occurred: {str(e)}")

def download_appointment_history_pdf(request):
    try:
        # Get the patient_id from the session (assuming 'user_id' is stored in the session)
        patient_id = request.session.get('user_id')

        # Query the latest appointment for the given patient_id
        latest_appointment = Hospital_patient_Response.objects.filter(res_patient_id=patient_id).order_by('-id').first()

        # Query the latest request date for the given patient_id (assuming Patient_hospital_request is your model)
        req_date = Patient_hospital_request.objects.filter(req_patient_id=patient_id).order_by('-id').first()

        if latest_appointment and req_date:
            # Generate PDF content
            pdf_content = generate_appointment_history_pdf(latest_appointment, req_date)

            # Create an HTTP response with PDF content for download
            response = HttpResponse(pdf_content, content_type='application/pdf')
            response['Content-Disposition'] = 'attachment; filename="Hospital appointment.pdf"'
            return response
        else:
            # Handle case where no appointment history found
            return HttpResponse("No appointment history found for this patient.")

    except Exception as e:
        # Handle any other exceptions (e.g., database errors)
        return HttpResponse(f"Error occurred: {str(e)}")



def patient_doctor_appointment_history(request):
    try:
        # Get the patient_id from the session (assuming 'user_id' is stored in the session)
        patient_id = request.session.get('user_id')

        # Check if patient_id is present in the session
        if not patient_id:
            return HttpResponse("User ID not found in session.")

        # Query the latest appointment for the given patient_id
        latest_appointment = Doctor_patient_Response.objects.filter(res_patient_id=patient_id).order_by('-id').first()

        # Query the latest request date for the given patient_id (assuming Patient_hospital_request is your model)
        req_date = Patient_doctor_request.objects.filter(req_patient_id=patient_id).order_by('-id').first()
        
        if latest_appointment and req_date:
            # Render the HTML template for the appointment history
            context = {
                'latest_appointment': latest_appointment,
                'req_date': req_date,
            }
            return render(request, 'appointment_history/patient_doctor_appointment_history.html', context)
        else:
            # Handle case where no appointment history found
            return HttpResponse("No appointment history found for this patient.")

    except Exception as e:
        # Handle any other exceptions (e.g., database errors)
        return HttpResponse(f"Error occurred: {str(e)}")





from django.shortcuts import render, redirect
from django.http import HttpResponse

import random
import string

def generate_jitsi_link():
    
    # Generate a random room name (for simplicity, using a random string of characters)
    room_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))  # Generates a random string of length 10

    # Construct the Jitsi Meet link
    jitsi_link = f"https://meet.jit.si/{room_name}"

    return jitsi_link

from django.shortcuts import render, redirect
from django.http import HttpResponse


def confirm_appointment(request):
    if request.method == 'POST':
        appointment_id = request.POST.get('appointment_id')

        if not appointment_id:
            return HttpResponse("Invalid appointment ID.")

        # Use filter() instead of get() to retrieve multiple objects
        consultations = Doctor_patient_Response.objects.filter(res_doc_appointment_id=appointment_id)
        
        if consultations.exists():
            for consultation in consultations:
                # Generate a new Jitsi Meet link
                jitsi_link = generate_jitsi_link()

                # Update each consultation with the new Jitsi Meet link
                consultation.jitsi_link = jitsi_link
                consultation.save()

            return HttpResponse("Jitsi Meet links generated successfully.")
        else:
            return HttpResponse("No matching appointment found.")

    return HttpResponse("Invalid request.")


from django.shortcuts import render, HttpResponse
import pdb

def doctor_inbox(request):
    
    doctor_id = request.session.get('user_id')
    patient_doc_requests = Patient_doctor_request.objects.filter(req_doctor_id=doctor_id)
    patient_doc_response = Doctor_patient_Response.objects.filter(res_doctor_id=doctor_id)
    
    if patient_doc_requests.exists():
        # Merge both dictionaries into one
        context = {
            'patient_doc_requests': patient_doc_requests,
            'patient_doc_response': patient_doc_response
        }
        return render(request, 'cards/doctor_inbox.html', context)
    else:
        return HttpResponse("No matching appointment found.")



def patient_doctor_appointment_response(request):
    
       
    doctor_id = request.session.get('user_id')
    
    all_appointment = Doctor_patient_Response.objects.filter(res_doctor_id=doctor_id)
    
    if all_appointment.exists():
        
        return render(request, 'patient/patient_appointments.html', {'all_appointment': all_appointment})
    else:
        return HttpResponse("No matching appointment found.")
    

def hospital_inbox(request):
    
    hospital_id = request.session.get('user_id')
    hospital = Hospital.objects.get(pk=hospital_id)  
    
    patient_requests = Patient_hospital_request.objects.filter(req_hospital_id=hospital_id)
    hospital_response=Hospital_patient_Response.objects.filter(res_hospital_id=hospital_id)
    if patient_requests.exists():
        return render(request, 'cards/hospital_inbox.html', {'hospital': hospital, 'patient_requests': patient_requests,'hospital_response': hospital_response})
    else:
        return HttpResponse("No matching appointment found.")
    
def patient_doctor_list(request):
    patient_id = request.session.get('user_id')

    all_appointment = Doctor_patient_Response.objects.filter(res_patient_id=patient_id).order_by('-id')
    if all_appointment.exists():
        return render(request, 'patient/doctor_appointments.html', {'all_appointment': all_appointment})
    else:
        return HttpResponse("No matching appointment found.")

def patient_hospital_list(request):
    hospital_id = request.session.get('user_id')
    
    all_appointment = Hospital_patient_Response.objects.filter(res_hospital_id=hospital_id)
    if all_appointment.exists():

        return render(request, 'patient/hospital_appointments.html', {'all_appointment': all_appointment})
    else:
        return HttpResponse("No matching appointment found.")
    

def hospital_list(request):
    all_hospital=Hospital.objects.all()
    if all_hospital:
        return render(request, 'patient/hospital_list.html', {'all_hospital': all_hospital})
    else:
        return HttpResponse("No match found.")
    
def doctor_list(request):
    all_doctor=Doctor.objects.all()
    if all_doctor:
        return render(request, 'patient/doctor_list.html', {'all_doctor': all_doctor})
    else:
        return HttpResponse("No match found.")