from django.db import models
from django_multitenant.fields import TenantForeignKey
from django_multitenant.models import TenantModel
from django_multitenant.mixins import *

# Create your models here.

ACTIVATION_STATUS_CHOICES = (
    (0, 0),
    (1, 1),
    (2, 2)
)


class Hospital(TenantModel):
    name = models.CharField(max_length=200, null=False, blank=False)
    email = models.EmailField(max_length=200, null=False, blank=False)
    address = models.TextField(null=True, blank=True)
    activation_status = models.IntegerField(choices=ACTIVATION_STATUS_CHOICES, default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class TenantMeta:
        tenant_field_name = 'id'

    def __str__(self):
        return f"{self.id}-{self.name}"


class Department(TenantModel):
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name="departments", null=False, blank=False)
    name = models.CharField(max_length=50, null=False, blank=False)
    activation_status = models.IntegerField(choices=ACTIVATION_STATUS_CHOICES, default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class TenantMeta:
        tenant_field_name = 'hospital_id'

    def __str__(self):
        return f"{self.id}-{self.name}"


