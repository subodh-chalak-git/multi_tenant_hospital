from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from hospital_app.serializers import DepartmentSerializer
from hospital_app.models import Hospital, Department
from rest_framework.permissions import IsAuthenticated
# Create your views here.


class DepartmentViewSet(ModelViewSet):
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Department.objects.all()
        return queryset