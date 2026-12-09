from django.urls import path
from .views import (
    DoctorDetailView,
    DoctorListCreateView,
    MappingDetailView,
    MappingListCreateView,
    PatientDetailView,
    PatientListCreateView,
)

urlpatterns = [
    # Patient APIs
    path('patients/', PatientListCreateView.as_view(), name='patient-list-create'),
    path('patients/<int:pk>/', PatientDetailView.as_view(), name='patient-detail'),

    # Doctor APIs
    path('doctors/', DoctorListCreateView.as_view(), name='doctor-list-create'),
    path('doctors/<int:pk>/', DoctorDetailView.as_view(), name='doctor-detail'),

    # Patient-Doctor Mapping APIs
    path('mappings/', MappingListCreateView.as_view(), name='mapping-list-create'),
    path('mappings/<int:id>/', MappingDetailView.as_view(), name='mapping-detail'),
]