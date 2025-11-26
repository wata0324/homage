from django.db import models
from django.urls import reverse


class Song(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name="曲名"
    )
    album = models.CharField(
        max_length=100,
        verbose_name="アルバム"
    )

    def __str__(self):
        return f'{self.album} - {self.title}'

    def get_absolute_url(self):
        return "/" 
        
    class Meta:
        verbose_name = "楽曲"
        verbose_name_plural = "リスト"
        ordering = ["title"]


class Bunngaku(models.Model):
    title = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="作品名"
    )
    sakusya = models.CharField(
        max_length=100,
        verbose_name="著者名"
    )
    summary = models.TextField(
        verbose_name="概要"
    )

    def __str__(self):
        return f'{self.title} ({self.sakusya})'

    class Meta:
        verbose_name="文学作品"
        verbose_name_plural = "文学作品リスト"


class Homage(models.Model):
    song = models.ForeignKey(
        Song,
        on_delete=models.CASCADE,
        verbose_name="オマージュ元",
        related_name='related_homages'
    )
    literature = models.ForeignKey( 
        Bunngaku, 
        on_delete=models.CASCADE, 
        verbose_name='オマージュ先作品'
    )
    relation = models.CharField(
        max_length=50, 
        blank=True, 
        verbose_name='関係性の種類'
    )
    description = models.TextField(
        verbose_name= "Supplement",
        blank=True,
        null=True,
        help_text="補足情報"
    )

    def __str__(self):
        return f'{self.song.title} -> {self.literature.title}'

    class Meta:
        verbose_name ="オマージュ関係"
        verbose_name_plural = "オマージュ関係リスト"