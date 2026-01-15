from django.db import models
from django.contrib.auth.models import User,AbstractUser
# Create your models here.
class Post(models.Model):
    Category_List = [("FUN","Fun"),("TECH","Tech"),("PSYCHO","Psycho"),("PROGRAM","Programming"),("GENERAL","General"),("STORY","Story"),("EVENT","Events")]
    category = models.CharField(choices=Category_List)
    contant = models.TextField(max_length=500)
    posted_at = models.DateTimeField(auto_now_add=True)
    Creater = models.ForeignKey(User,on_delete=models.CASCADE,related_name="posts")
    def __str__(self):
        return self.contant
    
class comments(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE,related_name="usercomments")
    commenter = models.ForeignKey(User,on_delete=models.CASCADE)
    comment = models.TextField(max_length=400)
    comment_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.comment

class Profile(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="profile")
    bio = models.TextField(max_length=200)
    def __str__(self):
        return self.user.username

class Save(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="saves")
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    def __str__(self):
        return self.user.username +" Saved " + self.post.contant