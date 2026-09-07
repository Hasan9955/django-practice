from django.shortcuts import render, redirect
from first_app.forms import StudentForm
from . import models


# Create your views here.

def home(request):
    students = models.StudentModel.objects.all()

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            # form.save(commit=False)  # Save the form data without committing to the database
            print("Form is valid. Data saved to the database.", form.cleaned_data)
            form = StudentForm()
            students = models.StudentModel.objects.all()
    else: 
        form = StudentForm()
 

    return render(request, 'home.html', {"students": students, "form": form})



def delete_student(request, roll):
    student = models.StudentModel.objects.get(pk=roll)
    student.delete()
    return redirect('home')