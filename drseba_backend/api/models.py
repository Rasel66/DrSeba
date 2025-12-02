from django.db import models

# Create your models here.

DAYS_OF_WEEK = (
    ('', '--SELECT--'),
    ('sat', 'Saturday'),
    ('sun', 'Sunday'),
    ('mon', 'Monday'),
    ('tue', 'Tuesday'),
    ('wed', 'Wednesday'),
    ('thu', 'Thursday'),
    ('fri', 'Friday'),
)

class Department(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
class Doctor(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='department_of_doctor')
    degree = models.CharField(max_length=255, blank=True, null=True)
    chamber = models.CharField(max_length=255, blank=True, null=True)
    phone_no = models.CharField(max_length=20)
    visit_fee = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
    

class DoctorSchedule(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT, related_name='doctor_schedule')
    day_of_week = models.CharField(max_length=15, choices=DAYS_OF_WEEK)
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_patients = models.PositiveIntegerField(default=20)

class Patient(models.Model):
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20, unique=True)
    address = models.TextField(blank=True, null=True)
    password_hash = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name='patient_appointment')
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT, related_name='doctor_appointment')
    date = models.DateField()
    serial_no = models.IntegerField()
    status = models.CharField(max_length=20, default="pending")