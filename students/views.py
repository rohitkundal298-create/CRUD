from django.shortcuts import render,redirect
from .models import Student
 
def create_student(request):
    if request.method=="POST":
        name =request.POST.get('name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        course=request.POST.get('course')


        Student.objects.create(
            name=name,
            email=email,
            age=age,
            course=course
        )
        return redirect("student_list")
    return render (request,"create.html")

def student_list(request):
    students=Student.objects.all()

    return render(request,"student.html",{
        "students":students
    })

def update_student(request,id):
    student=Student.objects.get(id=id)
    
    if request.method=="POST":
        student.name=request.POST.get('name')
        student.email=request.POST.get('email')
        student.age=request.POST.get('age')
        student.course=request.POST.get('course')

        student.save()

        return redirect('student_list')


    return render(request,"update.html",{
        "student":student
    })

def delete_student(request,id):

    student=Student.objects.get(id=id)

    if request.method=="POST":

    
        student =Student.objects.get(id=id)
        student.delete()

    return redirect("student_list")

