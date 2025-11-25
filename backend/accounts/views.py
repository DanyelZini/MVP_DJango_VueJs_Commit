from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.authtoken.models import Token

from .serializers import RegisterSerializer

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = RegisterSerializer(data = request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            token, _ = Token.objects.get_or_create(user = user)
            data = serializer.data
            data['token'] = token.key
            return Response(data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        if not username or not password:
            return Response(
                {'detail': 'Informar username e passowd'},
                status=status.HTTP_400_BAD_REQUEST,
            )
            
        user = authenticate(username=username, password=password)
        
        if not user:
            return Response(
                {'detail': 'Credenciais invalidas'},
                status=status.HTTP_400_BAD_REQUEST,
            )
            
        token, _ = Token.objects.get_or_create(user=user)
        return Response(
                {'token': token.key},
                status=status.HTTP_200_OK,
            )