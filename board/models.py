from django.db import models
from django.contrib.auth.models import User
from ckeditor_uploader.fields import RichTextUploadingField

class Ad(models.Model):
    CAT_CHOICES = [
        ('TNK', 'Танки'), ('HL', 'Хилы'), ('DD', 'ДД'),
        ('TRD', 'Торговцы'), ('GM', 'Гилдмастеры'), ('QST', 'Квестгиверы'),
        ('BS', 'Кузнецы'), ('TN', 'Кожевники'), ('ALC', 'Зельевары'), ('MAG', 'Мастера заклинаний'),
    ]
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=3, choices=CAT_CHOICES)
    title = models.CharField(max_length=255)
    content = RichTextUploadingField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

class Response(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='responses')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
