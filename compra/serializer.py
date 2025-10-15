from rest_framework import serializers
from .models import Marca,Tienda,Tipo_producto,Periodo,Compra,Detalle_compra

class MarcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Marca
        fields = ('id','nombre','descripcion')
    
class TiendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tienda
        fields = ('id','nombre','descripcion')

class TipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tipo_producto
        fields = ('id','nombre','descripcion')

class PeriodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Periodo
        fields = ('numero_periodo ','fecha_inicio','fecha_final','cliente_ID','estatus')

class CompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Compra
        fields = ('invoice_code','numero_items','fecha_compra','tienda_ID','tipo_compra')

class DetalleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Detalle_compra
        fields = ('producto_code','nombre','tipo_produto_ID','marca_ID','departamento','talla','color','peso','cantidad','precio')
