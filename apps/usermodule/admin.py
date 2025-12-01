from django.contrib import admin

# Register your models here.

from .models import Student, Address, Student2, Address2,ImageGallery

admin.site.register(Student)
admin.site.register(Address)
admin.site.register(Student2)  
admin.site.register(Address2)
admin.site.register(ImageGallery)
