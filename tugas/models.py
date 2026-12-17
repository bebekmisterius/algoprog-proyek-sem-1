from django.db import models

# Create your models here.
class Tugas(models.Model):
    judul = models.CharField(max_length = 200)

    def __str__(self):
        return self.judul