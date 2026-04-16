from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from .models import Artikel
from .serializers import ArtikelSerializer

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticatedOrReadOnly])   # Set GEMBOK
def kelola_artikel(request):
   # Jika minta data
   if request.method == 'GET':
      semua_artikel = Artikel.objects.all()
      serializer = ArtikelSerializer(semua_artikel, many=True)
      return Response(serializer.data)
   
   # Jika ngirim data
   elif request.method == 'POST':
      serializer = ArtikelSerializer(data=request.data)
      if serializer.is_valid():
         serializer.save()
         return Response({'pesan':'Artikel berhasil dibuat!', 'data':serializer.data})
      return Response(serializer.errors)