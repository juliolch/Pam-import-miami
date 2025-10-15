from django.contrib import admin
from .models import Periodo,Compra,Detalle_compra,Marca,Tienda,Tipo_producto
class AdminPeriodo(admin.ModelAdmin):
    list_display=('numero_periodo','fecha_inicio','fecha_final')

class AdminCompra(admin.ModelAdmin):
    list_display=('invoice_code','numero_items')

class AdminDetalle_compra(admin.ModelAdmin):
    list_display=('nombre','producto_code')

class AdminMarca(admin.ModelAdmin):
    list_display=('nombre','descripcion')

class AdminTienda(admin.ModelAdmin):
    list_display=('nombre','descripcion')

class AdminTipoProducto(admin.ModelAdmin):
    list_display=('nombre','descripcion')

admin.site.register(Periodo,AdminPeriodo)
admin.site.register(Compra,AdminCompra)
admin.site.register(Detalle_compra,AdminDetalle_compra)
admin.site.register(Marca,AdminMarca)
admin.site.register(Tienda,AdminTienda)
admin.site.register(Tipo_producto,AdminTipoProducto)
