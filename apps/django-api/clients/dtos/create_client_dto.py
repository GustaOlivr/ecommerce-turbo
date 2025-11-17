# clients/dtos/client_create_dto.py
from rest_framework import serializers

class CreateClientDTO(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    email = serializers.EmailField()
