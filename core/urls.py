from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('students/',views.student_list,name='student_list'),
    path('students/add/',views.add_student,name='add_student'),
    path('students/<int:id>/edit/',
    views.update_student,
    name='update_student'
),

path(
    'students/<int:id>/delete/',
    views.delete_student,
    name='delete_student'
),
]