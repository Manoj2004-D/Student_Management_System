from django.shortcuts import(render,redirect,get_object_or_404)
from django.contrib import messages
from .forms import StudentForm
from .models import(Student,Department,Course)

# Create your views here.
def home(request):
    return render(request, 'home.html')


def dashboard(request):

    total_students = Student.objects.count()

    total_departments = Department.objects.count()

    total_courses = Course.objects.count()

    context = {

        "total_students": total_students,

        "total_departments":
        total_departments,

        "total_courses":
        total_courses,
    }

    return render(
        request,
        "dashboard.html",
        context
    )

def student_list(request):

    search_query = request.GET.get(
        "search",
        ""
    )

    department_id = request.GET.get(
        "department",
        ""
    )

    students = Student.objects.all()

    if search_query:

        students = students.filter(
            name__icontains=search_query
        )

    if department_id:

        students = students.filter(
            department_id=department_id
        )

    departments = Department.objects.all()

    return render(
        request,
        "students/student_list.html",
        {
            "students": students,
            "departments": departments,
            "search_query": search_query,
            "selected_department":
            department_id
        }
    )

def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()
            messages.success(
            request,
            "Student Added Successfully"
             )

            return redirect(
                "student_list"
            )
        else:
            print(form.errors)

    else:

        form = StudentForm()

    return render(
        request,
        "students/add_student.html",
        {"form": form}
    )


def update_student(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            messages.success(
    request,
    "Student Updated Successfully"
)

            return redirect(
                "student_list"
            )

    else:

        form = StudentForm(
            instance=student
        )

    return render(
        request,
        "students/update_student.html",
        {
            "form": form
        }
    )

def delete_student(request, id):
    
    
    print("DELETE VIEW CALLED")
    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == "POST":
        print("POST RECEIVED")
        student.delete()
        messages.success(
    request,
    "Student Deleted Successfully"
)

        return redirect(
            "student_list"
        )

    return render(
        request,
        "students/delete_student.html",
        {
            "student": student
        }
    )