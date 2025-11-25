from django.contrib import admin
from .models import Vehicle, ServiceType, Appointment

admin.site.register(Vehicle)
admin.site.register(ServiceType)
admin.site.register(Appointment)
