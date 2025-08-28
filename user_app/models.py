from django.db import models
from django.contrib.auth.models import AbstractUser
from django_multitenant.models import TenantModel
from django_multitenant.fields import TenantForeignKey
from hospital_app.models import Hospital

# Create your models here.

class User(AbstractUser, TenantModel):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('nurse', 'Nurse')
    )

    ACTIVATION_STATUS_CHOICES = (
        (0, 0),
        (1, 1),
        (2, 2)
    )

    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name='users', null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, null=False, blank=False)
    can_login = models.BooleanField(default=False)
    activation_status = models.IntegerField(choices=ACTIVATION_STATUS_CHOICES, default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class TenantMeta:
        tenant_field_name = 'hospital_id'
