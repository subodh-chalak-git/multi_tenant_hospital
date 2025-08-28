from hospital_app.models import Hospital, Department
from rest_framework.serializers import ModelSerializer

class DepartmentSerializer(ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"