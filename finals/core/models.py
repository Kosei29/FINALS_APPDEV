from django.db import models

class Student(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female')]

    name = models.CharField(max_length=100)
    address = models.TextField()
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    age = models.IntegerField()
    interest = models.CharField(max_length=100)
    course = models.CharField(max_length=100, blank=True)  # optional

    def __str__(self):
        return self.name