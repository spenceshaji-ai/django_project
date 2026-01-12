from django.shortcuts import redirect, render
from django.contrib import messages
from django.db.models import Count

from newapp.models import Batchregister, courseregister,departmentregister,Subjectregister,book,facultydepartment,studentregister

# Create your views here.


def createcourse(request):
    if request.method=='POST':
        coursename=request.POST.get('courseName')
        courseshortname=request.POST.get('shortName')
        coursetype=request.POST.get('courseType')
        course_obj = courseregister()
        
        course_obj.coursename=coursename
        course_obj.courseshortname=courseshortname
        course_obj.coursetype=coursetype
        course_obj.save()
        #messages.success(request, "Course registered successfully!")
        return view_courses(request)
    return render(request,"admin/courseregister.html")

def view_courses(request):
    courses = courseregister.objects.all()
    return render(request, 'admin/viewcourse.html', {'courses': courses})


def batch(request):
    if request.method=='POST':
      batchname=request.POST.get('batchname')
      batchdescription=request.POST.get('batchdescription')
      batch_obj= Batchregister()
      
      batch_obj.batchname=batchname
      batch_obj.batchdescription=batchdescription
      batch_obj.save()
      return viewbatch(request)
    return render(request, "admin/batchregister.html") 

def viewbatch(request):
  batches=Batchregister.objects.all()
  return render(request, 'admin/viewbatch.html',{'batches':batches})

def department(request):
    if request.method == 'POST':
        departmentname = request.POST.get('departmentname')
        departmentdescription = request.POST.get('departmentdescrption')
        department_obj = departmentregister()
        department_obj.departmentname = departmentname
        department_obj.departmentdescrption = departmentdescription
        department_obj.save()
        return veiwdepartment(request)
    return render(request, "admin/departmentregister.html")

def veiwdepartment(request):
   department=departmentregister.objects.all()
   return render(request,'admin/viewdepartment.html',{'department':department})


def deletedepartment(request,id):
    course_obj=departmentregister.objects.get(id=id)
    course_obj.delete()
    return veiwdepartment(request)

def deletecourse(request,id):
    course_obj=courseregister.objects.get(id=id)
    course_obj.delete()
    return view_courses(request)

def deletebatch(request,id):
    course_obj=Batchregister.objects.get(id=id)
    course_obj.delete()
    return viewbatch(request)


    
def edit_department(request, id):
    dept = departmentregister.objects.get(id=id)

    if request.method == 'POST':
        dept.departmentname = request.POST.get('departmentname')
        dept.departmentdescrption = request.POST.get('departmentdescrption')
        dept.save()
        return veiwdepartment(request)

    return render(request, 'admin/editdepartment.html', {'dept': dept})    


def edit_batch(request, id):
    batch = Batchregister.objects.get(id=id)

    if request.method == 'POST':
        batch.batchname = request.POST.get('batchname')
        batch.batchdescription = request.POST.get('batchdescription')
        batch.save()
        return viewbatch(request)

    return render(request, 'admin/editbatch.html', {'batch': batch})


def edit_course(request, id):
    course = courseregister.objects.get(id=id)

    if request.method == 'POST':
        course.coursename = request.POST.get('courseName')
        course.courseshortname = request.POST.get('shortName')
        course.coursetype = request.POST.get('courseType')
        course.save()
        return view_courses(request)

    return render(request, 'admin/editcourse.html', {'course': course})

def subjectreg(request):
    if request.method=='POST':
        subjectname=request.POST.get('subjectname')
        subjectdescription=request.POST.get('subjectdescription')
        subjectcode=request.POST.get('subjectcode')
        sub_obj = Subjectregister()
        
        sub_obj.subjectname=subjectname
        sub_obj.subjectdescription=subjectdescription
        sub_obj.subjectcode=subjectcode
        sub_obj.save()
        #messages.success(request, "Course registered successfully!")
        return view_subject(request)
        
    return render(request,"admin/subjectregister.html")

def view_subject(request):
    subjects = Subjectregister.objects.all()
    return render(request, 'admin/viewsubject.html', {'subjects': subjects})

def edit_subject(request, id):
    subject = Subjectregister.objects.get(id=id)

    if request.method == 'POST':
        subject.subjectname = request.POST.get('subjectname')
        subject.subjectdescription = request.POST.get('subjectdescription')
        subject.subjectcode = request.POST.get('subjectcode')
        subject.save()
        return view_subject(request)

    return render(request, 'admin/editsubject.html', {'subject': subject})


def delete_subject(request, id):
    subject = Subjectregister.objects.get(id=id)
    subject.delete()
    return view_subject(request)

def createbook(request):
    if request.method == 'POST':
        isbn = request.POST.get('isbn')
        title = request.POST.get('title')
        author = request.POST.get('author')
        edition = request.POST.get('edition')
        subject_id = request.POST.get('subject')

        subjecttitle = Subjectregister.objects.get(id=subject_id)

        book.objects.create(
            isbn=isbn,
            title=title,
            author=author,
            edition=edition,
            subject=subjecttitle
        )

        return redirect('view_book')   # IMPORTANT

    # THIS MUST ALWAYS RUN FOR GET
    subjectdata = Subjectregister.objects.all()
    print("Subjects sent to template:", subjectdata)
    return render(request, "admin/bookreg.html", {
        'subjectdata': subjectdata
    })


def view_book(request):
    books = book.objects.select_related('subject').all()
    return render(request, "admin/view_book.html", {'books': books})



def createfaculty(request):
    departmentdata = departmentregister.objects.all()

    if request.method == 'POST':
        facultyname = request.POST.get('facultyname')
        gender = request.POST.get('gender')
        dateofbirth = request.POST.get('dateofbirth')
        username = request.POST.get('username')
        password = request.POST.get('password')
        emailid = request.POST.get('emailid')
        department_id = request.POST.get('department')
        qualification = request.POST.get('qualification')

        # Check if username already exists
        if facultydepartment.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('facultyregister')

        department = departmentregister.objects.get(id=department_id)

        # Save faculty
        facultydepartment.objects.create(
            facultyname=facultyname,
            gender=gender,
            dateofbirth=dateofbirth,
            username=username,
            password=password,
            emailid=emailid,
            department=department,
            qualification=qualification
        )

        messages.success(request, "Faculty registered successfully")
        return redirect('faculty_list')   

    return render(request, 'admin/facultyregister.html', {
        'departmentdata': departmentdata
    })


def faculty_list(request):
    facultydata = facultydepartment.objects.select_related('department').all()
    return render(request, 'admin/viewfaculty.html', {
        'facultydata': facultydata
    })
def edit_faculty(request, id):
    faculty = facultydepartment.objects.get(id=id)
    departmentdata = departmentregister.objects.all()

    if request.method == 'POST':
        faculty.facultyname = request.POST.get('facultyname')
        faculty.gender = request.POST.get('gender')
        faculty.dateofbirth = request.POST.get('dateofbirth')
        faculty.username = request.POST.get('username')
        faculty.emailid = request.POST.get('emailid')
        faculty.department = departmentregister.objects.get(
            id=request.POST.get('department')
        )
        faculty.qualification = request.POST.get('qualification')

        faculty.save()
        messages.success(request, "Faculty updated successfully")
        return redirect('faculty_list')

    return render(request, 'admin/editfaculty.html', {
        'faculty': faculty,
        'departmentdata': departmentdata
    })
def delete_faculty(request, id):
    faculty = facultydepartment.objects.get(id=id)
    faculty.delete()
    messages.success(request, "Faculty deleted successfully")
    return redirect('faculty_list')


def studentreg(request):

    courses = courseregister.objects.all()
    batches = Batchregister.objects.all()

    if request.method == "POST":
        studentcode= request.POST.get('studentcode')
        course_id = request.POST.get('course')
        batch_id = request.POST.get('batch')
        gender = request.POST.get('gender')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        course = courseregister.objects.get(id=course_id)
        batch = Batchregister.objects.get(id=batch_id)

        studentregister.objects.create(
            studentcode=studentcode,
            course=course,
            batch=batch,
            gender=gender,
            contact=contact,
            email=email,
            username=username,
            password=password
        )
        return redirect('studentview')


    return render(request, 'admin/studentregister.html', {
        'courses': courses,
        'batches': batches
    })
def studentview(request):

    students = studentregister.objects.all()

    return render(request, 'admin/studentview.html', {
        'students': students
    })

def studentedit(request, id):
    student = studentregister.objects.get(id=id)
    courses = courseregister.objects.all()
    batches = Batchregister.objects.all()

    if request.method == "POST":
        student.studentcode = request.POST.get('studentcode')
        course_id = request.POST.get('course')
        batch_id = request.POST.get('batch')
        student.gender = request.POST.get('gender')
        student.contact = request.POST.get('contact')
        student.email = request.POST.get('email')
        student.username = request.POST.get('username')
        student.password = request.POST.get('password')

        # Update ForeignKeys
        student.course = courseregister.objects.get(id=course_id)
        student.batch = Batchregister.objects.get(id=batch_id)

        # Save the updated student
        student.save()

        messages.success(request, "Student updated successfully!")
        return redirect('studentview')

    return render(request, 'admin/studedit.html', {
        'student': student,
        'courses': courses,
        'batches': batches
    })

def studentdelete(request, id):
     
    student = studentregister.objects.get(id=id)
    student.delete()
    messages.success(request, "Student details deleted successfully!")
    return redirect('studentview')


def department_faculty_count(request):
    department_data = departmentregister.objects.annotate(
        faculty_count=Count('facultydepartment')
    )#filter(faculty_count__gt=0)   # INNER JOIN behavior

    return render(request, 'admin/reportofdepartmentandfaculty.html', {
        'department_data': department_data
    })

def course_student_count(request):
    course_data = courseregister.objects.annotate(
        student_count=Count('studentregister')   # LEFT JOIN
    )

    return render(request, 'admin/CourseStudentCount.html', {
        'course_data': course_data
    })



from django.http import JsonResponse

def ajax_faculty_by_department(request):
    department_id = request.GET.get('department_id')

    faculty = facultydepartment.objects.filter(department_id=department_id)

    data = []
    for f in faculty:
        data.append({
            'facultyname': f.facultyname,
            'gender': f.gender,
            'emailid': f.emailid,
            'qualification': f.qualification,
        })

    return JsonResponse(data, safe=False)

def faculty_by_department_page(request):
    departmentdata = departmentregister.objects.all()
    return render(request, 'admin/faculty_by_department.html', {
        'departmentdata': departmentdata
    })

def homepage(request):
    return render(request, 'admin/homepage.html')