from django.db import models

class Models(models.Models):
    title = models.CharField(
        max_length=155,
        verbose_name="Название книги")
    author = models.CharField(
        max_length=100,
        verbose_name="Автвор")
    description = models.TextField(
        verbose_name="Описание книги")
    price = models.IntegerField(
        max_length=50,
        verbose_name="Цена книги")
    published_date = models.DateField(
        verbose_name="Дата публикации")
    created_at = models.DateField(
        auto_now_add=True,
        verbose_name="Дата создания")

    
    def __str__(self):
        return self.title
    
    class Metta(models.Model):
        verbos_name = "Книги"
        verbos_name_plural = "Книги"

       