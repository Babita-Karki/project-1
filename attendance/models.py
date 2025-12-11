from django.db import models
from studentsdetail.models import Student
from facultys.models import Faculty

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10)  # Present or Absent

class Meta:
    db_table = 'attendance'

    def __str__(self):
        return f"{self.student}"
