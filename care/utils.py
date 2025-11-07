from .models import Patient,Doctor,Hospital,Patient_hospital_request,Patient_doctor_request

#patient id
def generate_patient_id():
    latest_patient = Patient.objects.order_by('-registration_date').first()
    if latest_patient:
        current_id = int(latest_patient.patient_id[5:]) + 1
        return f'vcnpt{current_id:03d}'
    else:
        return 'vcnpt001'
    

#doctor id 
def generate_doctor_id():
    #here latest_doctor is a variable to store and order the id by registration_date
    latest_doctor = Doctor.objects.order_by('-registration_date').first()
    if latest_doctor:
        current_id = int(latest_doctor.doctor_id[6:]) + 1
        return f'vcndoc{current_id:03d}'
    else:
        return 'vcndoc001'
        

def generate_hospital_id():
    # here latest_hospital is a variable to store and order the id by registration_date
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