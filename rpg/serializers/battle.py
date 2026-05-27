from rest_framework import serializers
from rpg.models import Battle


class BattleSerializer(serializers.ModelSerializer):

    def validate(self, data):
        c1 = data.get('character1')
        c2 = data.get('character2')

        if c1 and c2 and c1.id == c2.id:
            raise serializers.ValidationError(
                "Um personagem não pode batalhar contra si mesmo."
            )

        if c1 and c2 and c1.attack <= 0 and c2.attack <= 0:
            raise serializers.ValidationError(
                "Ambos os personagens têm ataque <= 0; a batalha nunca termina."
            )

        return data

    class Meta:
        model = Battle
        fields = '__all__'
        read_only_fields = ['winner']
