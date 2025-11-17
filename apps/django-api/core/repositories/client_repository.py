from .base_repository import BaseRepository
from core.models.client_entity import Client

class ClientRepository(BaseRepository):
    def __init__(self):
        super().__init__(Client)
