from rest_framework.serializers import ModelSerializer,CharField
from .models import Post,comments,Save,Profile
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

class postserializer(ModelSerializer):
    Creater = CharField(source="Creater.username", read_only=True)
    class Meta:
        model = Post
        fields = ["id","category","contant","Creater","posted_at"]

class Commentserializer(ModelSerializer):
    commenter = CharField(source="commenter.username")
    class Meta:
        model = comments
        fields = ["id","comment","comment_at","commenter"]

class Userserielizer(ModelSerializer):
    class Meta:
        model = User
        fields = ["username","password","first_name"]
    
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class ProfileSerielizer(ModelSerializer):
    user = CharField(source="Profile.user.username")
    class Meta:
        model = Profile
        fields = ["id","user","bio"]

class SaveSerielizer(ModelSerializer):
    class Meta:
        model = Save
        fields = ["id","post"]