from rest_framework import serializers
from .models import Artikel, Komentar

# Pelayan 1: Penerjemah artikel
class ArtikelSerializer(serializers.ModelSerializer):
   class Meta:
      model = Artikel
      # Pilih kolom
      fields = ['id', 'judul', 'konten']

class KomentarSerializer(serializers.ModelSerializer):
   class Meta:
      model = Komentar
      fields = ['id', 'artikel', 'isi_komentar', 'waktu_dibuat']