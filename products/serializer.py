from .models import products
from rest_framework.serializers import ModelSerializer

class prdserializer(ModelSerializer):
    class Meta:
        model = products
        fields = '__all__'

