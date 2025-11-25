from rest_framework import viewsets, permissions
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Vehicle, ServiceType, Appointment, UserProfile, ServiceHistory, Notification
from .serializers import (
    VehicleSerializer,
    ServiceTypeSerializer,
    AppointmentSerializer,
    UserProfileSerializer,
    ServiceHistorySerializer,
    NotificationSerializer
)
from .forms import VehicleForm


# ==========================
# DRF ViewSets
# ==========================

class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Vehicle.objects.all()
        return self.queryset.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ServiceTypeViewSet(viewsets.ModelViewSet):
    queryset = ServiceType.objects.all()
    serializer_class = ServiceTypeSerializer
    permission_classes = [IsAuthenticated]


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Appointment.objects.none()
        user = self.request.user
        if user.is_staff:
            return self.queryset.all()
        return self.queryset.filter(client=user)


# ==========================
# HTML Views
# ==========================

@login_required
def vehicle_list_html(request):
    vehicles = Vehicle.objects.filter(owner=request.user)
    return render(request, 'garage/admin/vehicle_list.html', {'vehicles': vehicles})


@login_required
def vehicle_add_html(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.owner = request.user
            vehicle.save()
            return redirect('vehicle_list_html')
    else:
        form = VehicleForm()
    return render(request, 'garage/admin/vehicle_add.html', {'form': form})


@login_required
def service_list_html(request):
    services = ServiceType.objects.all()
    return render(request, 'garage/admin/service_list.html', {'services': services})


@login_required
def appointment_list_html(request):
    if request.user.is_staff:
        appointments = Appointment.objects.all()
    else:
        appointments = Appointment.objects.filter(client=request.user)
    return render(request, 'garage/admin/appointment_list.html', {'appointments': appointments})


# ==========================
# API endpoints
# ==========================

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return self.queryset.all()
        return self.queryset.filter(user=user)


class ServiceHistoryViewSet(viewsets.ModelViewSet):
    queryset = ServiceHistory.objects.all()
    serializer_class = ServiceHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return self.queryset.all()
        return self.queryset.filter(vehicle__owner=user)


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return self.queryset.filter(user=user)


# ==========================
# Клиентские HTML Views
# ==========================

@login_required
def client_dashboard(request):
    # Подсчёт количества объектов для карточек
    vehicles = Vehicle.objects.filter(owner=request.user)
    appointments = Appointment.objects.filter(client=request.user)
    services = ServiceType.objects.all()  # Все доступные услуги

    return render(request, 'garage/client/dashboard.html', {
        'vehicles': vehicles,
        'appointments': appointments,
        'services': services,
        'vehicles_count': vehicles.count(),
        'appointments_count': appointments.count(),
        'services_count': services.count(),
    })


@login_required
def services(request):
    services = ServiceType.objects.all()
    return render(request, 'garage/client/services.html', {'services': services})


@login_required
def about(request):
    return render(request, 'garage/client/about.html')


@login_required
def booking(request):
    return render(request, 'garage/client/booking.html')

# ==========================
# Admin HTML Views
# ==========================


@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect('client_dashboard')

    return render(request, 'garage/admin/dashboard.html')
