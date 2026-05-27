from rest_framework import serializers
from rpg.models import Player


class PlayerSerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("O nome não pode ficar vazio.")
        return value

    class Meta:
        model = Player
        fields = '__all__'