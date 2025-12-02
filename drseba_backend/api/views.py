from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import *

@api_view(['GET'])
def get_department(request):
    departments = Department.objects.all()
    serializer = DepartmentSerializer(departments, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_doctors(request):
    doctors = Doctor.objects.all()
    serializer = DoctorSerializer(doctors, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def get_doctor_details(request, pk):
    doctor = Doctor.objects.get(id=pk)
    serializer = DoctorSerializer(doctor)
    return Response(serializer.data)

@api_view(['GET'])
def get_doctor_schedule(request, pk):
    schedule = DoctorSchedule.objects.filter(doctor_id=pk)
    serializer = DoctorScheduleSerializer(schedule, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def book_appointment(request):
    serializer = AppointmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': "Appointment Booked!", 'data': serializer.data})
    return Response(serializer.errors, status=400)