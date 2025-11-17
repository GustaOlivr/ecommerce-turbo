# clients/dtos/client_response_dto.py
from rest_framework import serializers

class ResponseClientDTO(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    email = serializers.EmailField()