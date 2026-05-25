from django.db import models


# This model represents a course
class Course(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# This model represents a student grade
class Student(models.Model):

    student_name = models.CharField(max_length=100)

    grade = models.IntegerField()

    comments = models.TextField()

    # Relationship: many students can belong to one course
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="students"
    )

    def __str__(self):
        return f"{self.student_name} - {self.course}"