from django.contrib.auth.models import User
from django.db.models import Q
from rest_framework import viewsets, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .models import Patient, Doctor, PatientDoctorMapping
from .serializers import (
    RegisterSerializer, UserSerializer,
    PatientSerializer, DoctorSerializer, MappingSerializer
)
from .permissions import IsOwnerOrReadOnly, IsCreatorOrReadOnly

class RegisterViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]
    def create(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)

class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated & IsOwnerOrReadOnly]

    def get_queryset(self):
        # list only my patients; detail will be filtered by object permission
        qs = Patient.objects.all()
        if self.action == 'list':
            return qs.filter(owner=self.request.user).order_by('-created_at')
        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all().order_by('name')
    permission_classes = [permissions.IsAuthenticated & IsCreatorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)

class MappingViewSet(viewsets.ModelViewSet):
    serializer_class = MappingSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = PatientDoctorMapping.objects.select_related('patient','doctor').all()

    def get_queryset(self):
        qs = super().get_queryset()
        patient_id = self.request.query_params.get('patient')
        if patient_id:
            qs = qs.filter(patient_id=patient_id)
        return qs.order_by('-created_at')

    @action(detail=False, methods=['get'], url_path=r'(?P<patient_id>\d+)')
    def doctors_for_patient(self, request, patient_id=None):
        mappings = PatientDoctorMapping.objects.filter(patient_id=patient_id).select_related('doctor')
        data = [{
            'mapping_id': m.id,
            'doctor': {
                'id': m.doctor.id,
                'name': m.doctor.name,
                'specialization': m.doctor.specialization,
                'email': m.doctor.email,
            }
        } for m in mappings]
        return Response(data)
