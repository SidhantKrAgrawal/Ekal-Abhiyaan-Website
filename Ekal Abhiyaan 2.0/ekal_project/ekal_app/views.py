from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import UserForm, UserProfileForm, StudentProfileForm, MentorProfileForm, AdminProfileForm
from .models import Student, Mentor, Admin, UserProfile
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def register(request, user_type):
    form = None
    if request.method == "POST":
        user_form = UserForm(request.POST)
        profile_form = UserProfileForm(request.POST)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = UserProfile.objects.create(user=user, **profile_form.cleaned_data)
            if user_type == 'student':
                form = StudentProfileForm(request.POST)
                if form.is_valid():
                    Student.objects.create(user_profile=profile, **form.cleaned_data)
            elif user_type == 'mentor':
                form = MentorProfileForm(request.POST)
                if form.is_valid():
                    Mentor.objects.create(user_profile=profile, **form.cleaned_data)
            elif user_type == 'admin':
                form = AdminProfileForm(request.POST)
                if form.is_valid():
                    Admin.objects.create(user_profile=profile, **form.cleaned_data)
            messages.success(request, f'Account created for {user_type}!')
            return redirect('login')
    else:
        user_form = UserForm()
        profile_form = UserProfileForm()
        if user_type == 'student':
            form = StudentProfileForm()
        elif user_type == 'mentor':
            form = MentorProfileForm()
        elif user_type == 'admin':
            form = AdminProfileForm()
    return render(request, 'register.html', {'user_form': user_form, 'profile_form': profile_form, 'form': form, 'user_type': user_type})

from django.contrib.auth.forms import AuthenticationForm

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        print("post")
        if form.is_valid():
            print("valid")
            user = form.get_user()
            login(request, user)
            print("login")
            user_profile = UserProfile.objects.get(user=user)
            #
            if hasattr(user_profile, 'student'):
                print("student")
                return redirect('student_portal')
            elif hasattr(user_profile, 'mentor'):
                return redirect('mentor_portal')
            elif hasattr(user_profile, 'admin'):
                return redirect('admin_portal')
            else:
                print("else")
        else:
            return render(request, 'login.html', {'form': form})

    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import UserProfile, Student, Mentor, Admin, Project, Task, Report
from .forms import ProjectSelectionForm,ReportForm

@login_required
def student_portal(request):
    user = request.user
    user_profile = UserProfile.objects.get(user=user)

    if hasattr(user_profile, 'student'):
        student = user_profile.student
        message = ''  # Initialize message variable
        completed_projects = []  # Initialize empty list for completed projects
        uncompleted_projects = []  # Initialize empty list for uncompleted projects
        completed_tasks = []  # Initialize empty list for completed tasks
        uncompleted_tasks = []  # Initialize empty list for uncompleted tasks
        tasks_details = []  # Initialize empty list for task details

        if student.status == 'Applied':
            message = "Your application is under process."
        elif student.status == 'Rejected':
            message = "You have been rejected."
        elif student.status == 'Selected':
            message = "You have been selected."
            selected_projects = student.projects.all()
            
            for project in selected_projects:
                if project.status == 'Completed':
                    completed_projects.append(project)
                elif project.status == 'Uncompleted':
                    uncompleted_projects.append(project)

                project_tasks = project.tasks.all()
                for task in project_tasks:
                    task_details = {
                        'name': task.name,
                        'deadline': task.deadline,
                        'status': task.status,
                        'comments': task.comments,
                        'mentor_name': student.mentor.user_profile.user.username,
                    }
                    tasks_details.append(task_details)

                    if task.status == 'Completed':
                        completed_tasks.append(task)
                    elif task.status == 'Uncompleted':
                        uncompleted_tasks.append(task)

        # Handle report form
        if request.method == 'POST':
            report_form = ReportForm(request.POST, request.FILES, student_id=student.id)
            if report_form.is_valid():
                new_report = report_form.save(commit=False)
                new_report.save()

                # Add the student to the submitted_by field
                new_report.submitted_by.set([student])

                # Update project status and its tasks
                project = new_report.project
                project.status = 'Completed'
                project.save()
                project.tasks.update(status='Completed')

                message = 'Report submitted successfully!'
        else:
            report_form = ReportForm(student_id=student.id)

        context = {
            'message': message,
            'completed_projects': completed_projects,
            'uncompleted_projects': uncompleted_projects,
            'completed_tasks': completed_tasks,
            'uncompleted_tasks': uncompleted_tasks,
            'tasks_details': tasks_details,
            'report_form': report_form,
        }

        return render(request, 'student_portal.html', context)
    else:
        return redirect('home')




# Mentor portal view
@login_required
def mentor_portal(request):
    user = request.user
    user_profile = UserProfile.objects.get(user=user)

    if hasattr(user_profile, 'mentor'):
        
        return render(request, 'mentor_portal.html')
    else:
        return redirect('home')

from django.db.models import Count
from .forms import ProjectMentorForm, UpdateStudentStatusForm, AssignProjectAndMentorForm

# Admin portal view
@login_required
def admin_portal(request):
    user = request.user
    user_profile = UserProfile.objects.get(user=user)

    if hasattr(user_profile, 'admin'):
        projects = Project.objects.all()
        reports = Report.objects.all()

        # Section 1
        students = Student.objects.filter(status='Applied')
        applications = [
            {
                'id': student.id,
                'name': student.user_profile.user.username,
                'contact_number': student.user_profile.contact_number,
                'address': student.user_profile.address,
                'city': student.user_profile.city,
                'state': student.user_profile.state,
                'pincode': student.user_profile.pincode,
                'date_of_birth': student.user_profile.date_of_birth,
                'gender': student.user_profile.gender,
                'course_name': student.course_name,
                'institute_name': student.institute_name,
                'expected_year': student.expected_year,
                'occupation': student.occupation,
                'work_exp': student.work_exp,
                'current_company': student.current_company,
                'current_designation': student.current_designation,
                'preferred_position': student.preferred_position,
                'preferred_city': student.preferred_city
            }
            for student in students]

        # Section 2
        students_selected = Student.objects.filter(status='Selected').annotate(num_projects=Count('projects')).filter(num_projects=0, mentor__isnull=True)
        selected_students = [
            {
                'id': student.id,
                'name': student.user_profile.user.username,
                'institute_name': student.institute_name,
                'work_exp': student.work_exp,
                'course_name': student.course_name,
                'occupation': student.occupation,
                'project': 'Not Assigned',
                'mentor': 'Not Assigned'
            }
            for student in students_selected]

        form_status = UpdateStudentStatusForm()
        form_assign = AssignProjectAndMentorForm()

        # Section 3
        project_mentor_form = ProjectMentorForm(request.POST or None)
        selected_students_section3 = []
        if project_mentor_form.is_valid():
            selected_project = project_mentor_form.cleaned_data.get('project')
            selected_mentor = project_mentor_form.cleaned_data.get('mentor')
            selected_students_section3 = Student.objects.filter(projects=selected_project, mentor=selected_mentor)

        selected_students_section3_final = [
            {
                'id': student.id,
                'name': student.user_profile.user.username,
                'institute_name': student.institute_name,
                'work_exp': student.work_exp,
                'course_name': student.course_name,
                'occupation': student.occupation,
            }
            for student in selected_students_section3
        ]
        
        context = {
            'projects': projects, 
            'applications': applications, 
            'form_status': form_status, 
            'selected_students': selected_students, 
            'form_assign': form_assign,
            'project_mentor_form': project_mentor_form,
            'selected_students_section3': selected_students_section3_final,
            'reports': reports
        }
        
        return render(request, 'admin_portal.html', context)
    else:
        return redirect('home')

def home(request):
    return render(request, 'home.html')

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Student  # Ensure this import is at the top of the file
from .forms import UpdateStudentStatusForm


@login_required
def update_status(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = UpdateStudentStatusForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('admin_portal')
    else:
        form = UpdateStudentStatusForm(instance=student)
    return render(request, 'update_status.html', {'form': form})

from .forms import AssignProjectAndMentorForm
def assign_project_mentor(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = AssignProjectAndMentorForm(request.POST)
        if form.is_valid():
            project = form.cleaned_data.get('project')
            mentor = form.cleaned_data.get('mentor')
            student.projects.add(project)  # Add the project to the student's projects
            student.mentor = mentor
            student.save()
    return redirect('admin_portal')



