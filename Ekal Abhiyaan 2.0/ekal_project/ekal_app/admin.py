from django.contrib import admin
from .models import UserProfile, Student, Mentor, Admin, Project, Task, Report

# Register your models here.
admin.site.register(UserProfile)
admin.site.register(Student)
admin.site.register(Mentor)
admin.site.register(Admin)
admin.site.register(Project)
admin.site.register(Task)
admin.site.register(Report)
