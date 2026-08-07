from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated

from .models import Student
from .serializers import StudentSerializer


# -----------------------------
# PUBLIC API
# -----------------------------
class StudentList(APIView):

    permission_classes = [AllowAny]

    def get(self, request):

        students = Student.objects.all()

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)


# -----------------------------
# PRIVATE API
# -----------------------------
class StudentCreate(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,
                            status=status.HTTP_201_CREATED)

        return Response(serializer.errors,
                        status=status.HTTP_400_BAD_REQUEST)