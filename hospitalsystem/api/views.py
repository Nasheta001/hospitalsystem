from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from django.http.response import JsonResponse
from .models import Patient, Doctor, Appointment
from .serializers import PatientSerializer, DoctorSerializer, AppointmentSerializer

# ----------------- Patient API -----------------
@csrf_exempt
def PatientAPI(request, id=0):

    if request.method == 'GET':
        if id == 0:
            patients = Patient.objects.all()
            serializer = PatientSerializer(patients, many=True)
            return JsonResponse(serializer.data, safe=False)

    elif request.method == 'POST':
        data = JSONParser().parse(request)
        serializer = PatientSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Patient Saved Successfully!", safe=False)
        return JsonResponse("Failed to Save!", safe=False)

    elif request.method == 'PUT':
        data = JSONParser().parse(request)
        patient = Patient.objects.get(id=id)
        serializer = PatientSerializer(patient, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Patient Updated Successfully!", safe=False)
        return JsonResponse("Failed to Update!", safe=False)

    elif request.method == 'DELETE':
        patient = Patient.objects.get(id=id)
        patient.delete()
        return JsonResponse("Patient Deleted Successfully!", safe=False)


# ----------------- Doctor API -----------------
@csrf_exempt
def DoctorAPI(request, id=0):
    if request.method == 'GET':
        if id == 0:
            doctors = Doctor.objects.all()
            serializer = DoctorSerializer(doctors, many=True)
            return JsonResponse(serializer.data, safe=False)

    elif request.method == 'POST':
        data = JSONParser().parse(request)
        serializer = DoctorSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Doctor Saved Successfully!", safe=False)
        return JsonResponse("Failed to Save!", safe=False)

    elif request.method == 'PUT':
        data = JSONParser().parse(request)
        doctor = Doctor.objects.get(id=id)
        serializer = DoctorSerializer(doctor, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Doctor Updated Successfully!", safe=False)
        return JsonResponse("Failed to Update!", safe=False)

    elif request.method == 'DELETE':
        doctor = Doctor.objects.get(id=id)
        doctor.delete()
        return JsonResponse("Doctor Deleted Successfully!", safe=False)


# ----------------- Appointment API -----------------
@csrf_exempt
def AppointmentAPI(request, id=0):
    if request.method == 'GET':
        if id == 0:
            appointments = Appointment.objects.all()
            serializer = AppointmentSerializer(appointments, many=True)
            return JsonResponse(serializer.data, safe=False)

    elif request.method == 'POST':
        data = JSONParser().parse(request)
        serializer = AppointmentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Appointment Saved Successfully!", safe=False)
        return JsonResponse("Failed to Save!", safe=False)

    elif request.method == 'PUT':
        data = JSONParser().parse(request)
        appointment = Appointment.objects.get(id=id)
        serializer = AppointmentSerializer(appointment, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse("Appointment Updated Successfully!", safe=False)
        return JsonResponse("Failed to Update!", safe=False)

    elif request.method == 'DELETE':
        appointment = Appointment.objects.get(id=id)
        appointment.delete()
        return JsonResponse("Appointment Deleted Successfully!", safe=False)
