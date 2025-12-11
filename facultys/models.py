from django.db import models

class Faculty(models.Model):
    employee_id = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)

    def __str__(self):
        return self.name