from django.db import models

class Proyecto(models.Model):
    nombre=models.CharField(max_length=100)
    url=models.CharField(max_length=100)
    descripcion=models.CharField(max_length=100)
    def __str__(self):
        return self.nombre