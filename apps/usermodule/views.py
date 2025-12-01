from django.shortcuts import render, redirect, get_object_or_404
from .models import Address, Student, Student2,ImageGallery
from django.db.models import Count
from .forms import StudentForm, StudentForm2,ImageForm

# Create your views here.
def student_count_by_city(request):
    cities = Address.objects.annotate(
        student_count=Count('students')
    ).order_by('-student_count')
    print(cities.query)
    return render(request, 'usermodule/student_count_by_city.html', {'cities': cities})

def list_students(request):
    students = Student.objects.all()
    return render(request, 'usermodule/list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_students')
    else:
        form = StudentForm()
    return render(request, 'usermodule/form.html', {'form': form})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('list_students')
    else:
        form = StudentForm(instance=student)
    return render(request, 'usermodule/form.html', {'form': form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('list_students')


def list_students2(request):
    students = Student2.objects.all()
    return render(request, 'usermodule/list2.html', {'students': students})

def add_student2(request):
    if request.method == 'POST':
        form = StudentForm2(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_students2')
    else:
        form = StudentForm2()
    return render(request, 'usermodule/form2.html', {'form': form})
def upload_image(request):
    if request.method == 'POST':
        form = ImageForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('upload_image')
    else:
        form = ImageForm()
    
    images = ImageGallery.objects.all()
    return render(request, 'usermodule/image_page.html', {'form': form, 'images': images})