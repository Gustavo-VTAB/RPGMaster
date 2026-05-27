from django.db import models
from rpg.models.player import Player


class Character(models.Model):
    name = models.CharField(max_length=50)
    life = models.IntegerField()
    attack = models.IntegerField()
    player = models.ForeignKey(
        Player,
        on_delete=models.CASCADE,
        related_name='characters',
    )

    def __str__(self):
        return f"{self.name} (HP {self.life} / ATK {self.attack})"