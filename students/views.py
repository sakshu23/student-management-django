from django.shortcuts import render, redirect
from django.db.models import Max
from .models import Student


def student_list(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'students/student_list.html', {'students': students})


def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        course = request.POST.get('course')

        last_roll = Student.objects.aggregate(Max('roll_number'))['roll_number__max']

        if last_roll:
            new_roll = last_roll + 1
        else:
            new_roll = 1

        Student.objects.create(
            name=name,
            roll_number=new_roll,
            email=email,
            course=course
        )

        return redirect('student_list')

    return render(request, 'students/add_student.html')


def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.course = request.POST.get('course')
        student.save()
        return redirect('student_list')

    return render(request, 'students/edit_student.html', {'student': student})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')