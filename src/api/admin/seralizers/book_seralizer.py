from rest_framework.serializers import ModelSerializer
from apps.kitob.models import Book


class BookSeralizer(ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'
