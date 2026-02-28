from django.db import models




class Ciudad(models.Model):
    ciudad = models.CharField(max_length=100)

    def __str__(self):
        return self.ciudad

class TipoDocumento(models.Model):
    tipo=models.CharField(max_length=50)
    def __str__(self):
        return self.tipo



class Persona(models.Model):
    tipo_documento = models.ForeignKey('TipoDocumento', on_delete=models.CASCADE)
    documento=models.BigIntegerField(unique=True)
    nombre=models.CharField(max_length=50)
    apellido=models.CharField(max_length=50)
    genero=models.CharField(max_length=25)
    correo=models.EmailField()
    fecha_nacimiento=models.DateField()
    id_ciudad=models.ForeignKey(Ciudad,on_delete=models.CASCADE)

    def __str__(self):
        return f" {self.nombre} {self.apellido}"

class Genero(models.Model):
    nombre=models.CharField(max_length=25)


