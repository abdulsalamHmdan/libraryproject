from django.shortcuts import render
from .models import Address, Student
from django.db.models import Count

# Create your views here.
def student_count_by_city(request):
    
    cities = Address.objects.annotate(
        student_count=Count('students')
    ).order_by('-student_count')

    
    return render(request, 'bookmodule/student_count_by_city.html', {'cities': cities})