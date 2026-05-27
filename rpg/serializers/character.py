from rest_framework import serializers
from rpg.models import Character


class CharacterSerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("O nome não pode ficar vazio.")
        return value

    def validate_life(self, value):
        if value <= 0:
            raise serializers.ValidationError("A vida (life) deve ser maior que zero.")
        return value

    def validate_attack(self, value):
        if value < 0:
            raise serializers.ValidationError("O ataque (attack) não pode ser negativo.")
        return value

    class Meta:
        model = Character
        fields = '__all__'