from django.contrib import admin
from .models import Proyecto
# Register your models here.
admin.site.register(Proyecto)
class Proyecto(admin.ModelAdmin):
    list_display = ("id", "nombre", "url","descripcion")