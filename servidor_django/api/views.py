from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt

from .models import Usuario

import json
 
@csrf_exempt

def insertar(request):

    if request.method == 'POST':

        data = json.loads(request.body)

        nombre = data.get('nombre', '').strip()

        if not nombre:

            return JsonResponse({"error": "Nombre requerido"}, status=400)

        Usuario.objects.create(nombre=nombre)

        return JsonResponse({"mensaje": "Usuario insertado"}, status=201)
 
@csrf_exempt

def usuarios(request):

    if request.method == 'GET':

        data = list(Usuario.objects.values())

        return JsonResponse(data, safe=False)
 
@csrf_exempt

def buscar(request, codigo):

    try:

        u = Usuario.objects.get(pk=codigo)

        return JsonResponse({"codigo": u.id, "nombre": u.nombre})

    except Usuario.DoesNotExist:

        return JsonResponse({"error": "Usuario no encontrado"}, status=404)
 
@csrf_exempt

def modificar(request):

    if request.method == 'PUT':

        data = json.loads(request.body)

        codigo = data.get('codigo')

        nombre = data.get('nombre', '').strip()

        if not codigo or not nombre:

            return JsonResponse({"error": "Datos requeridos"}, status=400)

        try:

            u = Usuario.objects.get(pk=codigo)

            u.nombre = nombre

            u.save()

            return JsonResponse({"mensaje": "Usuario modificado"})

        except Usuario.DoesNotExist:

            return JsonResponse({"error": "Usuario no encontrado"}, status=404)
 
@csrf_exempt

def eliminar(request, codigo):

    try:

        u = Usuario.objects.get(pk=codigo)

        u.delete()

        return JsonResponse({"mensaje": "Usuario eliminado"})

    except Usuario.DoesNotExist:

        return JsonResponse({"error": "Usuario no encontrado"}, status=404)

 

# Create your views here.
