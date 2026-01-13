from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from .models import Post,comments
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serielizer import postserializer,Commentserializer,Userserielizer

# Create your views here.

class PostView(APIView):
    def get(self,request):
        data = Post.objects.all()
        serielize = postserializer(data,many = True)
        return Response(serielize.data)

class registerUser(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        serielizer = Userserielizer(data = request.data)
        if serielizer.is_valid():
            user = serielizer.save()
            token,_ = Token.objects.get_or_create(user = user)
            return Response({
                "user": serielizer.data.get("username"),
                "token": token.key
            }, status=status.HTTP_201_CREATED)
        else:
            return Response(serielizer.errors,400)