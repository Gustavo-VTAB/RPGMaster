from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404
from drf_spectacular.utils import extend_schema
from rpg.models import Character, Inventory, Item
from rpg.serializers import CharacterSerializer, ItemSerializer
from rpg.pagination import DefaultPagination


class CharacterList(generics.ListCreateAPIView):
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer


class CharacterDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer
    lookup_field = 'id'


class CharacterInventory(APIView):

    @extend_schema(responses=ItemSerializer(many=True))
    def get(self, request, id):
        character = get_object_or_404(Character, id=id)
        items = Item.objects.filter(inventories__character_id=id)
        paginator = DefaultPagination()
        page = paginator.paginate_queryset(items, request)
        serializer = ItemSerializer(page, many=True)
        response = paginator.get_paginated_response(serializer.data)
        response.data['character'] = CharacterSerializer(character).data
        return response


class EquipItem(APIView):

    @extend_schema(request=None, responses=CharacterSerializer)
    def post(self, request, id, item_id):
        character = get_object_or_404(Character, id=id)

        inventory = Inventory.objects.filter(
            character_id=id, item_id=item_id
        ).first()

        if not inventory:
            return Response(
                {'error': 'Item not in inventory!'},
                status=status.HTTP_404_NOT_FOUND,
            )

        item = get_object_or_404(Item, id=item_id)

        character.attack += item.damage
        character.save()

        return Response({
            'message': f'{character.name} equipped {item.name}!',
            'character': CharacterSerializer(character).data,
            'item_equipped': ItemSerializer(item).data,
        })