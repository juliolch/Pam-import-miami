from django.contrib import admin
from .models import Cliente,Membresia,Membresia_Nivel

class AdminCliente(admin.ModelAdmin):
    list_display = ('nombres','apellidos')

class AdminMembrasia(admin.ModelAdmin):
    list_display = ('nombre','departamento')

class AdminNivel(admin.ModelAdmin):
    list_display = ('Indice','Membresia_ID','Monto_minimo','Monto_maximo','Comision')

admin.site.register(Cliente,AdminCliente)
admin.site.register(Membresia,AdminMembrasia)
admin.site.register(Membresia_Nivel,AdminNivel)

# Register your models here.
