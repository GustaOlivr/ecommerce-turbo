# controllers/client_controller.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from clients.services.client_service import ClientService
from clients.dtos.create_client_dto import CreateClientDTO
from clients.dtos.client_response_dto import ResponseClientDTO
from clients.dtos.update_client_dto import UpdateClientDTO
from drf_spectacular.utils import extend_schema


class ClientController(APIView):
    service = ClientService()
    serializer_class = CreateClientDTO

    def get(self, request):
        clients = self.service.list_clients()
        serializer = ResponseClientDTO(clients, many=True)
        return Response(serializer.data)

    @extend_schema(request=CreateClientDTO, responses={201: ResponseClientDTO})
    def post(self, request):
        dto = self.serializer_class(data=request.data)
        dto.is_valid(raise_exception=True)

        client = self.service.create_client(
            name=dto.validated_data["name"],
            email=dto.validated_data["email"]
        )

        response = ResponseClientDTO(client)
        return Response(response.data, status=status.HTTP_201_CREATED)
