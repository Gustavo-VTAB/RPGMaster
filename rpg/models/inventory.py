from django.db import models
from rpg.models.character import Character
from rpg.models.item import Item


class Inventory(models.Model):
    character = models.ForeignKey(
        Character, on_delete=models.CASCADE, related_name='inventories',
    )
    item = models.ForeignKey(
        Item, on_delete=models.CASCADE, related_name='inventories',
    )

    def __str__(self):
        return f"Inventory #{self.id} - char {self.character_id} / item {self.item_id}"