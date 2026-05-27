from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404
from rpg.models import Player, Character
from drf_spectacular.utils import extend_schema
from rpg.serializers import PlayerSerializer, CharacterSerializer
from rpg.pagination import DefaultPagination


class PlayerList(generics.ListCreateAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer


class PlayerDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer
    lookup_field = 'id'


class PlayerCharacters(APIView):

    @extend_schema(responses=CharacterSerializer(many=True))
    def get(self, request, id):
        player = get_object_or_404(Player, id=id)
        characters = Character.objects.filter(player_id=id)
        paginator = DefaultPagination()
        page = paginator.paginate_queryset(characters, request)
        serializer = CharacterSerializer(page, many=True)
        response = paginator.get_paginated_response(serializer.data)
        response.data['player'] = PlayerSerializer(player).data
        return response