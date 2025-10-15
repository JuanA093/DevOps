from django.urls import path

from . import views
 
urlpatterns = [

    path('insertar', views.insertar),

    path('usuarios', views.usuarios),

    path('buscar/<int:codigo>', views.buscar),

    path('modificar', views.modificar),

    path('eliminar/<int:codigo>', views.eliminar),

]

 
