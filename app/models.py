from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.IntegerField()

    class Meta:
        db_table = "Student"

    def __str__(self):
        return self.name     
