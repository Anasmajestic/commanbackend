from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student, Client
from .serializers import StudentSerializer, ClientSerializer

from django.shortcuts import render

# Create your views here.

class StudentList(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    def delete(self, request):
        Student.objects.all().delete()
        return Response(status=204)
    
    def put(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, data=request.data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    
class ClientList(APIView):
    def get(self, request):
        students = Client.objects.all()
        serializer = ClientSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    def delete(self, request):
        Client.objects.all().delete()
        return Response(status=204)
    
    def put(self, request):
        students = Client.objects.all()
        serializer = ClientSerializer(students, data=request.data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

def home(request):
    return render(request,"home.html")