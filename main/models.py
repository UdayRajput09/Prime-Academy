from django.db import models

class ContactMessage(models.Model):
    name= models.CharField(max_length=100)
    email=models.EmailField()
    subject=models.CharField(max_length=200)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class AdmissionApplication(models.Model):
    COURSE_CHOICES = [
        ('undergraduate', 'Undergraduate'),
        ('graduate', 'Graduate'),
        ('doctor', 'Doctor'),
        ('certificate', 'Certificate'),
        ('non-degree', 'Non-Degree'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    course = models.CharField(max_length=20, choices=COURSE_CHOICES)
    question_or_comments = models.TextField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone_number}"



class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    image = models.ImageField(upload_to='testimonials/') 
    message = models.TextField()
    rating = models.IntegerField(default=5)

    def __str__(self):
        return self.name


class News(models.Model):
    name = models.CharField(max_length=100)
    category=models.CharField(max_length=50)
    title = models.CharField(max_length=100)
    post_desc=models.TextField()
    image = models.ImageField(upload_to='news/')
    post_date=models.DateField()

    def __str__(self):
        return self.name
    

class Event(models.Model):
    title = models.CharField(max_length=200)  
    description = models.TextField()  
    image = models.ImageField(upload_to='events/')  
    date = models.DateField()  
    time = models.TimeField()  
    category = models.CharField(max_length=100)  
    location = models.CharField(max_length=200)  
    participants = models.IntegerField()  

    def __str__(self):
        return self.title



class OurTeam(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='our_team/', null=True, blank=True)
    bio = models.TextField()

    def __str__(self):
        return self.name


class studentlifetestimonial(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='studentlifetestimonial/')
    desc = models.TextField()

    def __str__(self):
        return self.name
    


class campusfacilities(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='campusfacilities/')
    desc = models.TextField()

    def __str__(self):
        return self.name
    

class gallery(models.Model):
    image = models.ImageField(upload_to='gallery/')

    def __str__(self):
        return "Gallery Image"



class faculty(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    image = models.ImageField(upload_to='faculty/')

    def __str__(self):
        return self.name
    


class program(models.Model):
    image = models.ImageField(upload_to='program/')
    tag = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    desc = models.TextField()
    years = models.IntegerField(max_length=20)
    credits = models.IntegerField(max_length=300)

    def __str__(self):
        return self.title
    


