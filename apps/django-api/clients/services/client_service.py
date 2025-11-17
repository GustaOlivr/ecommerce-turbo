from .base_service import BaseService
from clients.repositories.client_repository import ClientRepository

class ClientService(BaseService):
    def __init__(self):
        super().__init__(ClientRepository())

    def list_clients(self):
        return self.repository.get_all()

    def create_client(self, name, email):
        return self.repository.create(name=name, email=email)

    def update_client(self, id, **data):
        client = self.repository.get_by_id(id)
        if not client:
            return None
        return self.repository.update(client, **data)

    def delete_client(self, id):
        client = self.repository.get_by_id(id)
        if not client:
            return None
        return self.repository.delete(client)
