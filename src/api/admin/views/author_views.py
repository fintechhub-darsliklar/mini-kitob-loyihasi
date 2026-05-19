from rest_framework.viewsets import ModelViewSet
from api.admin.seralizers.author_seralizers import AuthorSeralizer
from apps.kitob.models import Author


class AuthorViewSet(ModelViewSet):
    serializer_class = AuthorSeralizer
    queryset = Author.objects.all()

