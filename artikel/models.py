from django.db import models

class Artikel(models.Model):
   judul = models.CharField(max_length=200)  # Teks pendek
   konten = models.TextField()               # Teks panjang

   def __str__(self):
      return self.judul
   
class Komentar(models.Model):
   # One-to-Many
   artikel = models.ForeignKey(Artikel, on_delete=models.CASCADE)
   isi_komentar = models.TextField()
   waktu_dibuat = models.DateTimeField(auto_now_add=True)   # Waktu otomatis

   def __str__(self):
      return f'Komentar di: {self.artikel.judul}'