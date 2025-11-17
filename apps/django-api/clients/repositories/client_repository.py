from .base_repository import BaseRepository
from clients.models.client_entity import Client

class ClientRepository(BaseRepository):
    def __init__(self):
        super().__init__(Client)
