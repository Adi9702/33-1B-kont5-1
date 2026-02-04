from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from book.models import Models
from book.serializers import ModelsSerialazers
from rest_framework.generics import CreateAPIView, ListAPIView, DestroyAPIView, UpdateAPIView 
from django.core.cache import cache

class BookListAPIView(ListAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerialazers

class BookCreateAPIView(CreateAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerialazers

class BookUpdateAPIView(UpdateAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerialazers

class BookDeleteAPIView(DestroyAPIView):
    queryset = Models.objects.all()
    serializer_class = ModelsSerialazers



books = cache.get('book_list')
if not books:
    books = Models.objects.select_related('author').prefetch_related('tags')
    books = list(books)
    cache.set('book_list', books, 60)
