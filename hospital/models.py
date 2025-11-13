from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    availability = models.BooleanField(default=True)
    avg_consult_time = models.IntegerField(default=10)  # in minutes

    def __str__(self):
        return f"Dr. {self.name} - {self.specialization}"


class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    phone = models.CharField(max_length=15)
    symptoms = models.TextField(blank=True, null=True)
    emergency = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    appointment_time = models.DateTimeField()
    status = models.CharField(max_length=20, default='Pending')  # Pending, Completed, Cancelled

    def __str__(self):
        return f"{self.patient.name} with {self.doctor.name}"


class Queue(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    position = models.IntegerField()
    estimated_wait_time = models.IntegerField()  # in minutes

    def __str__(self):
        return f"{self.patient.name} - Queue #{self.position}"

