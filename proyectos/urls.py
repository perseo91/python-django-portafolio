from django.urls import path,include
from proyectos import views

urlpatterns = [
    path('', views.index_proyecto, name='index_proyecto'),
    path('crear/', views.crear_proyecto, name='crear_proyecto'),
    path('editar/<int:id>', views.editar_proyecto, name='editar_proyecto'),
    path('eliminar/<int:pk>', views.eliminar_proyecto, name='eliminar_proyecto'),
   

]
