from rest_framework import serializers
from rpg.models import Inventory


class InventorySerializer(serializers.ModelSerializer):

    def validate(self, attrs):
        character = attrs.get('character', getattr(self.instance, 'character', None))
        item = attrs.get('item', getattr(self.instance, 'item', None))

        qs = Inventory.objects.filter(character=character, item=item)
        if self.instance:
            qs = qs.exclude(id=self.instance.id)

        if qs.exists():
            raise serializers.ValidationError(
                "Esse item já está no inventário desse personagem."
            )
        return attrs

    class Meta:
        model = Inventory
        fields = '__all__'