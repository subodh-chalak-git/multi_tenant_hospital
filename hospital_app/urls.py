from django.urls import path, include
from rest_framework.routers import DefaultRouter
from hospital_app.views import DepartmentViewSet


router = DefaultRouter()
router.register(r'department', DepartmentViewSet, basename='department')

urlpatterns = [
    path('', include(router.urls))
]