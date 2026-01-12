from django.urls import path
from . import views


urlpatterns = [
    #path('', views.adminhome,),
    path('coursereg/', views.createcourse,name="coursereg"),
    path('batchreg/',views.batch, name="batchreg"),
    path('depreg/',views.department,name='depreg'),
    path('deletedepartment/<id>',views.deletedepartment,name='deletedepartment'),
    path('deletecourse/<id>',views.deletecourse,name='deletecourse'),
    path('deletebatch/<id>',views.deletebatch,name='deletebatch'),  
    path('department/edit/<int:id>/', views.edit_department, name='edit_department'),
    path('batch/edit/<int:id>/', views.edit_batch, name='edit_batch'),
    path('course/edit/<int:id>/', views.edit_course, name='edit_course'),
    path('subreg/', views.subjectreg,name="subreg"),
    path('subject/edit/<int:id>/', views.edit_subject, name='edit_subject'),
    path('subject/delete/<int:id>/', views.delete_subject, name='delete_subject'),
    path('bookreg/',views.createbook,name="bookreg"),
    path('bookreg/view/', views.view_book, name='view_book'),
    path('faculty/', views.createfaculty, name='   '),
    path('faculty/list/', views.faculty_list, name='faculty_list'),
    path('faculty/edit/<int:id>/', views.edit_faculty, name='edit_faculty'),
    path('faculty/delete/<int:id>/', views.delete_faculty, name='delete_faculty'),
    path('studreg',views.studentreg,name='studreg'),
    path('studreg/view/',views.studentview,name='studentview'),
    path('studreg/edit/<int:id>/',views.studentedit,name='studentedit'),
    path('student/delete/<int:id>/',views.studentdelete, name='studentdelete'),
    path('department-faculty/',views.department_faculty_count,name='department_faculty_count'),
    path( 'course-student-count/',views.course_student_count,name='course_student_count'),
    path('ajax/faculty/', views.ajax_faculty_by_department, name='ajax_faculty'),
    path('faculty-by-department/', views.faculty_by_department_page, name='faculty_by_department'),
    path('homepage/', views.homepage, name='homepage'),
]