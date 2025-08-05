from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student
from .ml_model import predict_course, train_model

def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)

            if not student.course:
                student.course = predict_course(student.age, student.gender, student.interest)

            student.save()
            train_model()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'core/student_form.html', {'form': form})

def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save(commit=False)
            if not student.course:
                student.course = predict_course(student.age, student.gender, student.interest)
            student.save()
            train_model()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'core/student_form.html', {'form': form})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        train_model()
        return redirect('student_list')
    return render(request, 'core/student_confirm_delete.html', {'student': student})
