from rest_framework import serializers
from .models import Student, Client

class StudentSerializer(serializers.ModelSerializer):
    message= serializers.CharField(required=False, allow_blank=True)
    class Meta:
        model = Student
        fields = '__all__'

class ClientSerializer(serializers.ModelSerializer):
    message= serializers.CharField(required=False, allow_blank=True)
    class Meta:
        model = Client
        fields = '__all__'