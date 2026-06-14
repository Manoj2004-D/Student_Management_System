from django.db import models

# Create your models here.
class Department(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name

class Course(models.Model):

    title = models.CharField(
        max_length=100
    )

    credits = models.IntegerField()

    def __str__(self):
        return self.title


class Student(models.Model):

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    age = models.IntegerField()

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    courses = models.ManyToManyField(
        Course
    )

    def __str__(self):
        return self.name