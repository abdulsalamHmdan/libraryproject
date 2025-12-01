from django import forms
from .models import Student,Student2,ImageGallery

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'address']


class StudentForm2(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter full name'}),
            'age': forms.NumberInput(attrs={'min': 0, 'max': 120}),
            'addresses': forms.CheckboxSelectMultiple(),
        }

class ImageForm(forms.ModelForm):
    class Meta:
        model = ImageGallery
        fields = ['title', 'image']