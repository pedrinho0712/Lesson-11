from django.contrib import admin
from .models import Course, Student

# Register models so they appear in the Django Admin panel
admin.site.register(Course)
admin.site.register(Student)