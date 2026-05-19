from rest_framework.viewsets import ModelViewSet
from api.admin.seralizers.category_seralizer import CategorySeralizer
from apps.kitob.models import Category


class CategoryViewSet(ModelViewSet):
    serializer_class = CategorySeralizer
    queryset = Category.objects.all()

