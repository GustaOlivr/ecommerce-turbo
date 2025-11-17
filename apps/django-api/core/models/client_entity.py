from django.db import models
from .base_entity import BaseEntity

class Client(BaseEntity):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
