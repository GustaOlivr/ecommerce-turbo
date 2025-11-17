# clients/dtos/client_update_dto.py
from rest_framework import serializers

class UpdateClientDTO(serializers.Serializer):
    name = serializers.CharField(max_length=255, required=False)
    email = serializers.EmailField(required=False)
