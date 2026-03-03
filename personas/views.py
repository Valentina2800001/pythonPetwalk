from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import Usuario, Cliente, Vendedor
from django.contrib import messages


def iniciar_sesion(request):
    if request.method == "POST":
        correo = request.POST.get("CORREO")
        contraseña = request.POST.get("CONTRASEÑA")

        try:
            usuario = Usuario.objects.get(email=correo)
            if check_password(contraseña, usuario.password):
                request.session['usuario_id'] = usuario.id
                request.session['usuario_nombre'] = usuario.primer_nombre
                request.session['usuario_rol'] = usuario.rol

                if usuario.rol == "cliente":
                    return redirect('ladin_page')
                elif usuario.rol == "vendedor":
                    return redirect('panel_vendedor')   # ← corregido
                else:
                    messages.error(request, "Rol no reconocido")
            else:
                messages.error(request, "Correo o contraseña incorrectos")
        except Usuario.DoesNotExist:
            messages.error(request, "Correo o contraseña incorrectos")

    return render(request, "personas/inicio_sesion.html")


def registro_cliente(request):
    if request.method == 'POST':
        if request.POST['password'] != request.POST['confirm_password']:
            return render(request, 'personas/registro.html', {'error': 'Las contraseñas no coinciden'})

        usuario = Usuario.objects.create(
            primer_nombre=request.POST['primer_nombre'],
            segundo_nombre=request.POST.get('segundo_nombre'),
            primer_apellido=request.POST['primer_apellido'],
            segundo_apellido=request.POST.get('segundo_apellido'),
            tipo_doc=request.POST['tipo_doc'],
            numdoc=request.POST['numdoc'],
            fecha_nacimiento=request.POST['fecha_nacimiento'],
            telefono=request.POST['telefono'],
            direccion=request.POST['direccion'],
            email=request.POST['email'],
            rol="cliente",
            password=make_password(request.POST['password'])
        )
        Cliente.objects.create(usuario=usuario)
        return redirect('login')

    return render(request, 'personas/registro.html')


def registro_vendedor(request):
    if request.method == 'POST':
        if request.POST['password'] != request.POST['confirm_password']:
            return render(request, 'personas/registro.html', {'error': 'Las contraseñas no coinciden'})

        usuario = Usuario.objects.create(
            primer_nombre=request.POST['primer_nombre'],
            segundo_nombre=request.POST.get('segundo_nombre'),
            primer_apellido=request.POST['primer_apellido'],
            segundo_apellido=request.POST.get('segundo_apellido'),
            tipo_doc=request.POST['tipo_doc'],
            numdoc=request.POST['numdoc'],
            fecha_nacimiento=request.POST['fecha_nacimiento'],
            telefono=request.POST['telefono'],
            direccion=request.POST['direccion'],
            email=request.POST['email'],
            rol="vendedor",
            password=make_password(request.POST['password'])
        )
        Vendedor.objects.create(
            usuario=usuario,
            nombre_sucursal=request.POST.get('nombre_sucursal'),
            direccion_sucursal=request.POST.get('direccion_sucursal'),
            telefono_sucursal=request.POST.get('telefono_sucursal'),
        )
        return redirect('login')   # ← también faltaba este redirect

    return render(request, 'personas/registro.html')


def dashboard(request):
    return render(request, 'personas/dashboard.html')


def panel_vendedor(request):
    if not request.session.get('usuario_id'):
        return redirect('login')
    return render(request, 'personas/panel_vendedor.html')


def ladin_page(request):
    if not request.session.get('usuario_id'):
        return redirect('login')
    return render(request, 'personas/ladin_page.html')

def cerrar_sesion(request):
    request.session.flush() 
    return redirect('login')