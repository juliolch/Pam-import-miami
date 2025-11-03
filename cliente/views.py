from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status 
from models import Cliente,Membresia,Membresia_Nivel
from serializer import ClienteSerializer,MembresiaSerializer,NivelSerializer

"""CRUD Nivel"""    
class NivelDetail(APIView):
    def get_object(self, pk):
        try:
            return Membresia_Nivel.objects.get(pk=pk)
        except Membresia_Nivel.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Nivel = self.get_object(pk)
        if Nivel is None:
            return Response({"error":"Nivel no encontrado"},status=status.HTTP_404_BAD_REQUEST)
        serializer = NivelSerializer(Nivel)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Nivel = self.get_object(pk)
        if Nivel in None:
            return Response({"error":"Nivel no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = NivelSerializer(Nivel,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Nivel = self.get_object(pk)
        if Nivel is None:
            return Response({"error":"Nivel no encontrado"},status=status.HTTP_404_NOT_FOUND)
        Nivel.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class NivelList(APIView):
    def get(self,request):
        Nivel = Membresia_Nivel.objects.all()
        serializer = NivelSerializer(Nivel,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = NivelSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Membresia"""    
class MembresiaDetail(APIView):
    def get_object(self, pk):
        try:
            return Membresia.objects.get(pk=pk)
        except Membresia.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Membresia = self.get_object(pk)
        if Membresia is None:
            return Response({"error":"Membresia no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = MembresiaSerializer(Membresia)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Membresia = self.get_object(pk)
        if Membresia in None:
            return Response({"error":"Membresia no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = MembresiaSerializer(Membresia,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Membresia = self.get_object(pk)
        if Membresia is None:
            return Response({"error":"Membresia no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Membresia.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class MembresiaList(APIView):
    def get(self,request):
        Membresia = Membresia.objects.all()
        serializer = MembresiaSerializer(Membresia,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = MembresiaSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Cliente"""    
class ClienteDetail(APIView):
    def get_object(self, pk):
        try:
            return Cliente.objects.get(pk=pk)
        except Cliente.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Cliente = self.get_object(pk)
        if Cliente is None:
            return Response({"error":"Cliente no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = ClienteSerializer(Cliente)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Cliente = self.get_object(pk)
        if Cliente in None:
            return Response({"error":"Cliente no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = ClienteSerializer(Cliente,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Cliente = self.get_object(pk)
        if Cliente is None:
            return Response({"error":"Cliente no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Cliente.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class ClienteList(APIView):
    def get(self,request):
        Cliente = Cliente.objects.all()
        serializer = ClienteSerializer(Cliente,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = ClienteSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
