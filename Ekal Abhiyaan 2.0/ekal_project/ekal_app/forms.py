from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student, Mentor, Admin, UserProfile , Project

class UserForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['contact_number', 'address', 'city', 'state', 'pincode', 'date_of_birth', 'gender']

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['course_name', 'institute_name', 'expected_year', 'occupation', 'work_exp',
                  'current_company', 'current_designation', 'preferred_position', 'preferred_city']


class MentorProfileForm(forms.ModelForm):
    class Meta:
        model = Mentor
        fields = ['company_name', 'designation', 'work_exp', 'preferred_position', 'preferred_city']


class AdminProfileForm(forms.ModelForm):
    class Meta:
        model = Admin
        fields = []

class UpdateStudentStatusForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['status']
class AssignProjectAndMentorForm(forms.Form):
    project = forms.ModelChoiceField(queryset=Project.objects.all())
    mentor = forms.ModelChoiceField(queryset=Mentor.objects.all())

class ProjectMentorForm(forms.Form):
    project = forms.ModelChoiceField(queryset=Project.objects.all())
    mentor = forms.ModelChoiceField(queryset=Mentor.objects.all())

class ProjectSelectionForm(forms.Form):
    project = forms.ModelChoiceField(queryset=Project.objects.none())

    def __init__(self, *args, **kwargs):
        student = kwargs.pop('student', None)
        super(ProjectSelectionForm, self).__init__(*args, **kwargs)
        if student:
            self.fields['project'].queryset = student.projects.all()
from .models import Report
class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['title', 'file', 'project']

    def __init__(self, *args, **kwargs):
        student_id = kwargs.pop('student_id')
        super(ReportForm, self).__init__(*args, **kwargs)
        self.fields['project'].queryset = Student.objects.get(id=student_id).projects.all()
