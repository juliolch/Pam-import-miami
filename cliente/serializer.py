from rest_framework import serializers
from .models import Cliente,Membresia,Membresia_Nivel

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ('id','nombres','apellidos','telefono','pais','estado','direccion') 

class MembresiaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membresia
        fields = ('id','nombre','departamento','descripcion')

class NivelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Membresia_Nivel
        fields = ('id','Indice','Membresia_ID','Monto_minimo','Monto_maximo','Comision')