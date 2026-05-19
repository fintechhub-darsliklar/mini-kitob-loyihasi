from rest_framework.viewsets import ModelViewSet
from api.admin.seralizers.book_seralizer import BookSeralizer
from apps.kitob.models import Book


class BookViewSet(ModelViewSet):
    serializer_class = BookSeralizer
    queryset = Book.objects.all()

