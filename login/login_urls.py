from django.urls import path
from . import views

urlpatterns=[
    path('user/',views.admin_login, name='user'),
    path('logout/', views.admin_logout, name='logout'),
    path('guest-login/', views.guest_login, name='guest_login'),
    path('student-login/', views.student_login, name='student_login'),
]