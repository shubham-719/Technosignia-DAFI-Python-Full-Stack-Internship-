from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer

@api_view(["GET"])
def hello_world(request):
    return Response({
        "message": "Hello World!",
        "status": "success",
        "day": 17
    }, status=status.HTTP_200_OK)

@api_view(["GET"])
def student_list(request):
    # If the database contains students, return those records.
    # Otherwise, return sample records so the assignment works immediately.
    queryset = Student.objects.all().order_by("id")
    if queryset.exists():
        serializer = StudentSerializer(queryset, many=True)
        data = serializer.data
    else:
        sample_students = [
            {"id": 1, "name": "Shubham", "age": 22, "course": "M.Sc Computer Science", "email": "shubham@example.com"},
            {"id": 2, "name": "Rahul", "age": 23, "course": "B.Sc Computer Science", "email": "rahul@example.com"},
            {"id": 3, "name": "Amit", "age": 21, "course": "BCA", "email": "amit@example.com"},
        ]
        data = StudentSerializer(data=sample_students, many=True)
        data.is_valid(raise_exception=True)
        data = data.data

    return Response({
        "status": "success",
        "total_students": len(data),
        "data": data
    }, status=status.HTTP_200_OK)
