from django.shortcuts import redirect, render
from django.contrib import messages
from django.db.models import Count

from login.models import Admin, Guest,Student

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            admin = Admin.objects.get(username=username, password=password)
            # save login session
           # request.session['admin_id'] = admin.id
            return redirect('homepage')  # change if needed
        except Admin.DoesNotExist:
            return render(request, 'admin/admindashboard.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'admin/admindashboard.html')

def admin_logout(request):
    # Clear session if used
    request.session.flush()
    return render(request, 'admin/admindashboard.html')

def guest_login(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        # safety check
        if not email:
            return render(request, 'admin/guest.html', {
                'error': 'Email is required'
            })

        guest, created = Guest.objects.get_or_create(
            email=email,
            defaults={
                'name': name,
                'phone': phone
            }
        )

        # Store guest session
        request.session['guest_id'] = guest.id
        request.session['guest_name'] = guest.name
        request.session['user_type'] = 'guest'

        # ✅ Redirect to homepage after sign-in
        return redirect('homepage')

    return render(request, 'admin/guest.html')

def student_login(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        if not email:
            return render(request, 'admin/student_login.html', {
                'error': 'Email is required'
            })

        student, created = Student.objects.get_or_create(
            email=email,
            defaults={
                'name': name,
                'phone': phone
            }
        )

        # Save student session
        request.session['student_id'] = student.id
        request.session['student_name'] = student.name
        request.session['user_type'] = 'student'

        return redirect('homepage')

    return render(request, 'admin/studentlogin.html')
