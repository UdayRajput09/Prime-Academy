from django.contrib import admin
from .models import ContactMessage
from .models import AdmissionApplication
from .models import Testimonial , News , Event 
from .models import OurTeam
from .models import studentlifetestimonial , campusfacilities , gallery
from .models import faculty , program



admin.site.register(ContactMessage)
admin.site.register(AdmissionApplication)
admin.site.register(Testimonial)
admin.site.register(News)
admin.site.register(Event)

admin.site.register(OurTeam)

admin.site.register(studentlifetestimonial)
admin.site.register(campusfacilities)
admin.site.register(gallery)

admin.site.register(faculty)
admin.site.register(program)