from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializer import MarcaSerializer,TiendaSerializer,PeriodoSerializer,CompraSerializer,DetalleSerializer
from .models import Marca,Tienda,Periodo,Compra,Detalle_compra
from rest_framework.pagination import PageNumberPagination
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated

"""CRUD Periodo"""    
class PeriodoDetail(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get_object(self, pk):
        try:
            return Periodo.objects.get(pk=pk)
        except Periodo.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Periodo = self.get_object(pk)
        if Periodo is None:
            return Response({"error":"Periodo no encontrado"},status=status.HTTP_404_BAD_REQUEST)
        serializer = PeriodoSerializer(Periodo)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Periodo = self.get_object(pk)
        if Periodo in None:
            return Response({"error":"Periodo no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = PeriodoSerializer(Periodo,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Periodo = self.get_object(pk)
        if Periodo is None:
            return Response({"error":"Periodo no encontrado"},status=status.HTTP_404_NOT_FOUND)
        Periodo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class PeriodoList(APIView):
    def get(self,request):
        Periodo = Periodo.objects.all()
        serializer = PeriodoSerializer(Periodo,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = PeriodoSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Compra"""    
class CompraDetail(APIView):
    def get_object(self, pk):
        try:
            return Compra.objects.get(pk=pk)
        except Compra.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Compra = self.get_object(pk)
        if Compra is None:
            return Response({"error":"Compra no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = CompraSerializer(Compra)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Compra = self.get_object(pk)
        if Compra in None:
            return Response({"error":"Compra no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = CompraSerializer(Compra,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Compra = self.get_object(pk)
        if Compra is None:
            return Response({"error":"Compra no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Compra.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class CompraList(APIView):
    def get(self,request):
        Compra = Compra.objects.all()
        serializer = CompraSerializer(Compra,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = CompraSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Detalle"""    
class DetalleDetail(APIView):
    def get_object(self, pk):
        try:
            return Detalle_compra.objects.get(pk=pk)
        except Detalle_compra.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Detalle = self.get_object(pk)
        if Detalle is None:
            return Response({"error":"Detalle no encontrado"},status=status.HTTP_404_BAD_REQUEST)
        serializer = DetalleSerializer(Tienda)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Detalle = self.get_object(pk)
        if Detalle in None:
            return Response({"error":"Detalle no encontro"},status=status.HTTP_404_NOT_FOUND)
        serializer = DetalleSerializer(Tienda,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Detalle = self.get_object(pk)
        if Detalle is None:
            return Response({"error":"Detalle no encontrado"},status=status.HTTP_404_NOT_FOUND)
        Detalle.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class DetalleList(APIView):
    def get(self,request):
        Detalle = Detalle_compra.objects.all()
        serializer = TiendaSerializer(Detalle,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = DetalleSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)    

"""CRUD TIENDA"""    
class TiendaDetail(APIView):
    def get_object(self, pk):
        try:
            return Tienda.objects.get(pk=pk)
        except Tienda.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Tienda = self.get_object(pk)
        if Tienda is None:
            return Response({"error":"tienda no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = TiendaSerializer(Tienda)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Tienda = self.get_object(pk)
        if Tienda in None:
            return Response({"error":"tienda no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = TiendaSerializer(Tienda,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Tienda = self.get_object(pk)
        if Tienda is None:
            return Response({"error":"tienda no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Tienda.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class TiendaList(APIView):
    def get(self,request):
        tiendas = Tienda.objects.all()
        serializer = TiendaSerializer(tiendas,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = TiendaSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    
"""CRUD MARCA"""
class MarcaDetail(APIView):
    """Obtener marca especifica"""
    def get_object(self, pk):
        try:
            return Marca.objects.get(pk=pk)
        except Marca.DoesNotExist:
            return None
    
    """Solicitud Get especifica"""
    def get(self,request,pk):
        Marca = self.get_object(pk)
        if Marca is None:
            return Response({"error":"Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        serializer = MarcaSerializer(Marca)
        return Response(serializer.data)
    
    """Solicitud Put"""
    def put(self,request,pk):
        Marca = self.gel_object(pk)
        if Marca is None:
            return Response({"error":"Producto no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = MarcaSerializer(Marca, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    """Solicitud delete"""
    def delete(self, request, pk):
        Marca = self.get_object(pk)
        if Marca is None:
            return Response(
                {"Error":"Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
            )
        Marca.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class Marcalist(APIView):
    """Listar todos las marcars"""
    def get(self,request):
        marcas = Marca.objects.all()
        serializer = MarcaSerializer(marcas, many=True)
        return Response(serializer.data) 
    
    """Crear un nuevo producto"""
    def post(self,request):
        serializer = MarcaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST0)
    





    

        


    



class VistaHolaMundo(APIView):
    def get(self,request):
        return Response({
            'mensaje':'hola, mundo'
        })
    

