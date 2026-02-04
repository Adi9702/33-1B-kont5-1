from django.urls import path
from book.views import BookListAPIView, BookCreateAPIView, BookUpdateAPIView, BookDeleteAPIView

urlpatterns = [
    path("delete/", BookDeleteAPIView.as_view(), name='book-delete'),
    path("cread/", BookCreateAPIView.as_view(), name='book-cread'),
    path("update/", BookUpdateAPIView.as_view(), name='book-update'),
    path("list/", BookListAPIView.as_view(), name='book-list'),
]