from django.contrib.auth.models import User
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema
from rpg.serializers import UserSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]


class LogoutView(APIView):

    @extend_schema(request=None, responses={200: None})
    def post(self, request):
        token = getattr(request.user, 'auth_token', None)
        if token is not None:
            token.delete()
        return Response(
            {'message': 'Logout efetuado.'},
            status=status.HTTP_200_OK,
        )
