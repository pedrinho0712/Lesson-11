from django.shortcuts import render
from django import forms
from django.http import HttpResponseRedirect, JsonResponse
from django.urls import reverse

from .models import Course, Student


# This form is used to add a new student grade
class StudentForm(forms.Form):

    student_name = forms.CharField(
        label="Student Name",
        max_length=100
    )

    grade = forms.IntegerField(
        label="Grade"
    )

    comments = forms.CharField(
        label="Comments",
        widget=forms.Textarea
    )

    course = forms.ModelChoiceField(
        queryset=Course.objects.all(),
        label="Course"
    )


# This view shows all student grades from the database
def index(request):

    students = Student.objects.all()

    return render(request, "grades/index.html", {
        "students": students
    })


# This view handles GET and POST requests
# for adding a student grade
def add(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            student_name = form.cleaned_data["student_name"]

            grade = form.cleaned_data["grade"]

            comments = form.cleaned_data["comments"]

            course = form.cleaned_data["course"]

            Student.objects.create(
                student_name=student_name,
                grade=grade,
                comments=comments,
                course=course
            )

            return HttpResponseRedirect(
                reverse("grades:index")
            )

    else:

        form = StudentForm()

    return render(request, "grades/add.html", {
        "form": form
    })


# This API returns student data in JSON format
def students_api(request):

    students = list(
        Student.objects.values(
            "student_name",
            "grade",
            "comments"
        )
    )

    return JsonResponse({
        "students": students
    })
    