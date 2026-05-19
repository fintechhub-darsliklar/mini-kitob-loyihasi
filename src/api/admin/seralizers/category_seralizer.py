from rest_framework.serializers import ModelSerializer
from apps.kitob.models import Category


class CategorySeralizer(ModelSerializer):

    class Meta:
        model = Category
        fields = '__all__'
