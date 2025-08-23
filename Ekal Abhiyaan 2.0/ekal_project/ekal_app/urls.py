from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/<str:user_type>', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    # path('logout/', views.logout_view, name='logout'),
    path('student_portal/', views.student_portal, name='student_portal'),
    path('mentor_portal/', views.mentor_portal, name='mentor_portal'),
    path('admin_portal/', views.admin_portal, name='admin_portal'),
    path('update_status/<int:student_id>/', views.update_status, name='update_status'),
    path('assign_project_mentor/<int:student_id>/', views.assign_project_mentor, name='assign_project_mentor'),
]

