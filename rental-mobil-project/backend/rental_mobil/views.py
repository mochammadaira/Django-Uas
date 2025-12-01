# backend/rental/views.py
from rest_framework import viewsets
from .models import Mobil, Pelanggan, Pemesanan
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .serializers import MobilSerializer, PelangganSerializer, PemesananSerializer

class MobilViewSet(viewsets.ModelViewSet):
    queryset = Mobil.objects.all()
    serializer_class = MobilSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class PelangganViewSet(viewsets.ModelViewSet):
    queryset = Pelanggan.objects.all()
    serializer_class = PelangganSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class PemesananViewSet(viewsets.ModelViewSet):
    queryset = Pemesanan.objects.all()
    serializer_class = PemesananSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]