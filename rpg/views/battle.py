from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import get_object_or_404
from drf_spectacular.utils import extend_schema
from rpg.models import Battle
from rpg.serializers import BattleSerializer
from rpg.pagination import DefaultPagination


class BattleList(APIView):

    @extend_schema(operation_id='battles_list', responses=BattleSerializer(many=True))
    def get(self, request):
        battles = Battle.objects.all()
        paginator = DefaultPagination()
        page = paginator.paginate_queryset(battles, request)
        serializer = BattleSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    @extend_schema(request=BattleSerializer, responses=BattleSerializer)
    def post(self, request):
        serializer = BattleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        c1 = serializer.validated_data['character1']
        c2 = serializer.validated_data['character2']

        vida1 = c1.life
        vida2 = c2.life
        winner = None

        while vida1 > 0 and vida2 > 0:
            vida2 -= c1.attack
            if vida2 <= 0:
                winner = c1
                break

            vida1 -= c2.attack
            if vida1 <= 0:
                winner = c2
                break

        new_battle = Battle(character1=c1, character2=c2, winner=winner)
        new_battle.save()

        return Response({
            'message': 'Battle finished!',
            'winner': winner.name,
            'battle': BattleSerializer(new_battle).data,
        })


class BattleDetail(APIView):

    @extend_schema(operation_id='battles_retrieve', responses=BattleSerializer)
    def get(self, request, id):
        battle = get_object_or_404(Battle, id=id)
        return Response(BattleSerializer(battle).data)

    @extend_schema(responses={200: None})
    def delete(self, request, id):
        battle = get_object_or_404(Battle, id=id)
        battle.delete()
        return Response({'message': 'Battle deleted!'}, status=status.HTTP_200_OK)
