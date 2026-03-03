from django.db import models

#MODELO USUARIO
class Usuario(models.Model):
    primer_nombre = models.CharField(max_length=255)
    segundo_nombre = models.CharField(max_length=255, blank=True, null=True)
    primer_apellido = models.CharField(max_length=255)
    segundo_apellido = models.CharField(max_length=255, blank=True, null=True)
    tipo_doc = models.CharField(max_length=255)
    numdoc = models.BigIntegerField()
    fecha_nacimiento = models.DateField()
    telefono = models.BigIntegerField()
    direccion = models.CharField(max_length=255)
    rol = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def str(self):
        return f"{self.primer_nombre} {self.primer_apellido}"
    

#MODELO CLIENTE
class Cliente(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


#MODELO ADMINISTRADOR
class Administrador(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)


#MODELO VENDEDOR
class Vendedor(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    nombre_sucursal = models.CharField(max_length=255, blank=True, null=True)
    direccion_sucursal = models.CharField(max_length=255, blank=True, null=True)
    telefono_sucursal = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)