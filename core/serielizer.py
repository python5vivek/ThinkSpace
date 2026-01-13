from rest_framework.serializers import ModelSerializer
from .models import Post,comments
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

class postserializer(ModelSerializer):
    class Meta:
        model = Post
        fields = ["id","category","contant","Creater","posted_at"]

class Commentserializer(ModelSerializer):
    class Meta:
        model = comments
        fields = ["id","post","comment","comment_at","commenter"]

class Userserielizer(ModelSerializer):
    class Meta:
        model = User
        fields = ["username","password","first_name"]
    
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)