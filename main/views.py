from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth import authenticate , login
from django.contrib.auth.models import User

from .models import ContactMessage
from .models import AdmissionApplication
from .models import Testimonial , News , Event 
from .models import OurTeam
from .models import studentlifetestimonial , campusfacilities , gallery
from .models import faculty , program

def home_view(request):
    testimonials = Testimonial.objects.all()
    news = News.objects.all().order_by('-post_date')[:4]
    events = Event.objects.all().order_by('-date')[:8]
    return render(request, 'main/home.html', {
        'testimonials': testimonials,
        'news' : news ,
        'events' : events
        }
        )


def about_view(request):
    team_members = OurTeam.objects.all()
    return render(request, 'main/about.html' , {'team_members' : team_members})


def students_life_view(request):
    sl_testimonial = studentlifetestimonial.objects.all()
    c_facilities = campusfacilities.objects.all()
    sl_gallery = gallery.objects.all()
    return render(request, 'main/students-life.html' , {
        'sl_testimonial' : sl_testimonial, 
        'c_facilities' : c_facilities ,
        'sl_gallery' : sl_gallery
          })

def admissions_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        course = request.POST.get('course')
        question_or_comments = request.POST.get('question_or_comments')

        AdmissionApplication.objects.create(
            name=name,
            email=email,
            phone_number=phone_number,
            course=course,
            question_or_comments=question_or_comments
        )

        messages.success(request, "Your admission application has been submitted!")
        return redirect('/admissions?submitted=true')

    submitted = request.GET.get('submitted') == 'true'
    return render(request, 'main/admissions.html', {'success': submitted})

def academics_view(request):
    ac_faculty = faculty.objects.all()
    ac_program = program.objects.all()
    return render(request, 'main/academics.html' , {
        'ac_faculty' : ac_faculty,
        'ac_program' : ac_program
    })

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        messages.success(request, "Your message has been sent successfully!")
        return redirect('/contact') 

    return render(request, 'main/contact.html')



def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            return render(request, 'main/login.html', {'error': 'Invalid credentials'})
    return render(request, 'main/login.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'main/signup.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Signup successful! Please log in.')
        return redirect('login')

    return render(request, 'main/signup.html')