from django.urls import path, include
from .views import vehicle_list_html, vehicle_add_html, appointment_list_html, service_list_html
from rest_framework.routers import DefaultRouter
from .views import VehicleViewSet, ServiceTypeViewSet, AppointmentViewSet, UserProfileViewSet, ServiceHistoryViewSet, \
    NotificationViewSet, client_dashboard, about, booking, services

router = DefaultRouter()
router.register(r'vehicle', VehicleViewSet)
router.register(r'service', ServiceTypeViewSet)
router.register(r'appointment', AppointmentViewSet)
router.register(r'userprofile', UserProfileViewSet)
router.register(r'service-history', ServiceHistoryViewSet)
router.register(r'notification', NotificationViewSet)

urlpatterns = [
    path('vehicles/html/', vehicle_list_html, name='vehicle_list_html'),
    path('vehicles/add/', vehicle_add_html, name='vehicle_add_html'),
    path('appointments/html/', appointment_list_html, name='appointment_list_html'),
    path('services/html/', service_list_html, name='service_list_html'),

    path('api/', include(router.urls)),

    # client
    path('', client_dashboard, name='client_dashboard'),
    path('about/', about, name='about'),
    path('booking/', booking, name='booking'),
    path('services/', services, name='services'),
]

urlpatterns += router.urls
