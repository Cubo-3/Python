from django.shortcuts import render, redirect
from . models import Persona,TipoDocumento,Ciudad,Genero


def listar_personas(request):
    personas=Persona.objects.all()
    data={'personas':personas}
    return render(request,'personas/listar.html',data)


def mostrar_registro_persona(request):

    contexto = {
        'tipo_documentos': TipoDocumento.objects.all()
    }
    return render(request, 'personas/registrar.html', contexto)

from django.shortcuts import render, redirect
from .models import Persona, Ciudad, TipoDocumento

def registrar_persona(request):
    if request.method == 'POST':

        nombre_ciudad = request.POST.get('txt_ciudad', '').strip()
        ciudad_obj, created = Ciudad.objects.get_or_create(ciudad=nombre_ciudad.title())


        tipo_id = request.POST.get('txt_tipo_documento')
        tipo_doc_obj = TipoDocumento.objects.get(id=tipo_id)


        try:
            Persona.objects.create(
                tipo_documento=tipo_doc_obj,
                documento=request.POST.get('txt_documento'),
                nombre=request.POST.get('txt_nombre'),
                apellido=request.POST.get('txt_apellido'),
                genero=request.POST.get('txt_genero'),
                correo=request.POST.get('txt_correo'),
                fecha_nacimiento=request.POST.get('txt_fecha_nacimiento'),
                id_ciudad=ciudad_obj
            )
            return redirect('listar_personas')
        except Exception as e:

            print(f"Error al registrar: {e}")
            return redirect('mostrar_registro_persona')

    return redirect('mostrar_registro_persona')

def pre_editar_persona(request, id):
    tipo_documentos = TipoDocumento.objects.all()

    persona = Persona.objects.get(id=id)
    data = {
        'persona': persona,
        'tipo_documentos': tipo_documentos
    }
    return render(request, 'personas/editar.html', data)

def editar_persona(request):
    if request.method == 'POST':

        id_persona = request.POST['txt_id']
        documento = request.POST['txt_documento']
        id_tipo_documento = request.POST['txt_tipo_documento']
        nombre = request.POST['txt_nombre']
        apellido = request.POST['txt_apellido']
        genero = request.POST['txt_genero']
        correo = request.POST['txt_correo']
        fecha_nacimiento = request.POST['txt_fecha_nacimiento']


        nombre_ciudad = request.POST['txt_ciudad']

        tipo_doc_obj = TipoDocumento.objects.get(id=id_tipo_documento)


        ciudad_obj, created = Ciudad.objects.get_or_create(ciudad=nombre_ciudad.strip().title())

       
        persona = Persona.objects.get(id=id_persona)

        persona.tipo_documento = tipo_doc_obj
        persona.documento = documento
        persona.nombre = nombre
        persona.apellido = apellido
        persona.genero = genero
        persona.correo = correo
        persona.fecha_nacimiento = fecha_nacimiento
        persona.id_ciudad = ciudad_obj
        persona.save()

    return redirect('listar_personas')

def eliminar_persona(request,id):
    persona=Persona.objects.get(id=id)
    persona.delete()
    return redirect('listar_personas')



