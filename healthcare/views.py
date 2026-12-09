from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Doctor, Patient, PatientDoctorMapping
from .serializers import (
    DoctorSerializer,
    PatientDoctorMappingSerializer,
    PatientSerializer,
)


# 1. Patient Management Views
class PatientListCreateView(generics.ListCreateAPIView):
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)


# 2. Doctor Management Views
class DoctorListCreateView(generics.ListCreateAPIView):
    queryset = Doctor.objects.all().order_by('-created_at')
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]


# 3. Patient-Doctor Mapping Views
class MappingListCreateView(generics.ListCreateAPIView):
    queryset = PatientDoctorMapping.objects.select_related('patient', 'doctor').order_by('-assigned_at')
    serializer_class = PatientDoctorMappingSerializer
    permission_classes = [IsAuthenticated]


class MappingDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        """GET /api/mappings/<patient_id>/ - Retrieve all doctors assigned to a specific patient."""
        patient = get_object_or_404(Patient, id=id)
        mappings = PatientDoctorMapping.objects.filter(patient=patient).select_related('doctor')
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(
            {
                'patient_id': patient.id,
                'patient_name': patient.name,
                'assigned_doctors': serializer.data,
            },
            status=status.HTTP_200_OK,
        )

    def delete(self, request, id):
        """DELETE /api/mappings/<id>/ - Remove a doctor from a patient by mapping ID."""
        mapping = get_object_or_404(PatientDoctorMapping, id=id)
        mapping.delete()
        return Response(
            {'message': 'Doctor removed from patient successfully.'},
            status=status.HTTP_200_OK,
        )