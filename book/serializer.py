from .models import BookItemEntity
from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookItemEntity
        fields = "__all__"