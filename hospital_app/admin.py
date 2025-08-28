from django.contrib import admin
from hospital_app.models import Hospital, Department

# Register your models here.

@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
#
# @admin.register(Department)
# class DepartmentAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name')


admin.site.register(Department)