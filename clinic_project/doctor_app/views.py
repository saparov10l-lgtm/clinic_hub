from rest_framework import viewsets

from .models import Doctor, ReviewDoctor, ScheduleDoctor, Specialization
from .serializers import (
    DoctorSerializer,
    ReviewDoctorSerializer,
    ScheduleDoctorSerializer,
    SpecializationSerializer,
)


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class ScheduleDoctorViewSet(viewsets.ModelViewSet):
    queryset = ScheduleDoctor.objects.all()
    serializer_class = ScheduleDoctorSerializer


class ReviewDoctorViewSet(viewsets.ModelViewSet):
    queryset = ReviewDoctor.objects.all()
    serializer_class = ReviewDoctorSerializer


class SpecializationViewSet(viewsets.ModelViewSet):
    queryset = Specialization.objects.all()
    serializer_class = SpecializationSerializer
