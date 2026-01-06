from django.shortcuts import render,redirect, get_object_or_404
from .models import Proyecto

# Create your views here.
def index_proyecto(request):
    proyectos= Proyecto.objects.all()
    context={
        'lista_proyectos':proyectos
    }
    return render(request,'index.html',context)
def crear_proyecto(request):
    if request.method=='GET':
        return render(request,'crear_proyecto.html')
    if request.method=='POST': 
        nombre=request.POST['nombre']
        descripcion=request.POST['descripcion']
        url=request.POST.get('url')
        #instancia de la clase Proyecto
        proyecto=Proyecto(nombre=nombre, descripcion=descripcion, url=url)
        proyecto.save()
        return redirect('index_proyecto')
def editar_proyecto(request, id):
    proyecto = get_object_or_404(Proyecto, pk=id)
    if request.method == 'POST':
        proyecto.nombre = request.POST['nombre']
        proyecto.descripcion = request.POST['descripcion']
        proyecto.url = request.POST.get('url')
        proyecto.save()
        return redirect('index_proyecto')
    else:    
        context={
            'proyecto':proyecto
        }
        return render(request,'editar_proyecto.html',context)

def eliminar_proyecto(request,pk):
    proyecto=get_object_or_404(Proyecto,pk=pk)
    proyecto.delete()
    return redirect('index_proyecto')

from rest_framework import viewsets
from .serializers import ProyectoSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer    