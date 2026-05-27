from rest_framework import serializers
from rpg.models import Item


class ItemSerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("O nome não pode ficar vazio.")
        return value

    def validate_damage(self, value):
        if value < 0:
            raise serializers.ValidationError("O dano (damage) não pode ser negativo.")
        return value

    class Meta:
        model = Item
        fields = '__all__'