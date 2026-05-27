from django.db import models
from rpg.models.character import Character


class Battle(models.Model):
    character1 = models.ForeignKey(
        Character, on_delete=models.CASCADE, related_name='battles_as_character1',
    )
    character2 = models.ForeignKey(
        Character, on_delete=models.CASCADE, related_name='battles_as_character2',
    )
    winner = models.ForeignKey(
        Character, on_delete=models.CASCADE, related_name='battles_won',
    )

    def __str__(self):
        return f"Battle #{self.id} - winner {self.winner_id}"