from django.contrib import admin

from .models import (
    Department,
    Course,
    Student
)
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name"
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "credits"
    )

    search_fields = (
        "title",
    )

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "email",
        "age",
        "department"
    )

    search_fields = (
        "name",
        "email"
    )

    list_filter = (
        "department",
    )

    ordering = (
        "name",
    )

