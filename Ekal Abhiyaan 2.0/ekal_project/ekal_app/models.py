from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    contact_number = models.CharField(max_length=15)
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10)

class Student(models.Model):
    APPLICATION_STATUS = (
        ('Applied', 'Applied'),
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
    )
    status = models.CharField(max_length=10, choices=APPLICATION_STATUS, default='Applied')
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=100)
    institute_name = models.CharField(max_length=200)
    expected_year = models.IntegerField()
    occupation = models.CharField(max_length=100)
    work_exp = models.IntegerField()
    current_company = models.CharField(max_length=100)
    current_designation = models.CharField(max_length=100)
    preferred_position = models.CharField(max_length=100)
    preferred_city = models.CharField(max_length=100)
    projects = models.ManyToManyField('Project', related_name="students")
    mentor = models.ForeignKey('Mentor', on_delete=models.SET_NULL, null=True, blank=True)

class Mentor(models.Model):
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    designation = models.CharField(max_length=100)
    work_exp = models.IntegerField()
    preferred_position = models.CharField(max_length=100)
    preferred_city = models.CharField(max_length=100)
    
    

class Admin(models.Model):
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    # if admin needs more fields, add them here


class Project(models.Model):
    STATUS_CHOICES = [
        ('Completed', 'Completed'),
        ('Uncompleted', 'Uncompleted'),
    ]

    title = models.CharField(max_length=200)
    submission_by = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Uncompleted')
    


class Task(models.Model):
    STATUS_CHOICES = [
        ('Completed', 'Completed'),
        ('Uncompleted', 'Uncompleted'),
    ]

    name = models.CharField(max_length=200)
    deadline = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Uncompleted')
    comments = models.TextField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tasks")


class Report(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='reports/')
    submitted_by = models.ManyToManyField(Student, related_name="reports")
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
