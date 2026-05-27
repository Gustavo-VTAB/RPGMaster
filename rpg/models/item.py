from django.db import models


class Item(models.Model):
    name = models.CharField(max_length=100)
    damage = models.IntegerField()

    def __str__(self):
        return f"{self.name} (+{self.damage})"