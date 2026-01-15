from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from .models import Post,comments,Save,Profile,User
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serielizer import postserializer,Commentserializer,Userserielizer,SaveSerielizer,ProfileSerielizer

# Create your views here.

class PostView(APIView):
    def get(self,request):
        data = Post.objects.all()
        category = request.query_params.get("category")
        if category:
            data = data.filter(category=category)
        serielize = postserializer(data,many = True)
        return Response(serielize.data)
    def post(self,request):
        contant = request.data.get("contant")
        user = request.user
        category = request.data.get("category")
        Post.objects.create(contant=contant,category = category,Creater = user)
        return Response({"upload":"successful"},status=status.HTTP_201_CREATED)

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

class CommentView(APIView):
    def get(self,request,k):
        posts = Post.objects.filter(id=k).first()
        commentss = posts.usercomments.all() 
        if not posts:
            return Response({"message":"post not found"},status=status.HTTP_404_NOT_FOUND)
        serializer =  Commentserializer(commentss,many = True)
        return Response(serializer.data)
    def post(self,request,k):
        post = Post.objects.filter(id=k).first()
        if not post:
            return Response({"error": "Post not found"}, status=404)

        comment_text = request.data.get("comment")
        if not comment_text:
            return Response({"error": "Comment is required"}, status=400)

        post.usercomments.create(
            commenter=request.user, 
            comment=comment_text
        )
        return Response({"commented":"successful"},status=status.HTTP_201_CREATED)

class SaveView(APIView):
    def get(self,request):
        saved = Save.objects.filter(user = request.user)
        serielized = SaveSerielizer(saved,many=True)
        return Response(serielized.data)
    def post(self,request):
        postid = request.data.get("post")
        save = Save.objects.get_or_create(user = request.user,post = postid)
        return Response({"msg":"Done"},status=status.HTTP_200_OK)

class ProfileView(APIView):
    def get(self,username,request):
        users = User.objects.filter(username = username).first()
        if users:
            bio = users.profile.bio
            return Response({"bio":bio,"username":users.username,"name":users.first_name},status=status.HTTP_200_OK)
    def put(self,username,request):
        return Response({"msg":"Coming Soon"},status=status.HTTP_404_NOT_FOUND)