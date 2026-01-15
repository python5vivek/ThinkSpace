from django.urls import path
from .views import PostView,registerUser,CommentView,ProfileView,SaveView
from rest_framework.authtoken.views import obtain_auth_token
urlpatterns = [
    path("posts",PostView.as_view(),name="home"),
    path("Register",registerUser.as_view()),
    path("login",obtain_auth_token,name="login"),
    path("posts/<int:k>/comments",CommentView.as_view()),
    path("save",SaveView.as_view()),
    path("profile/<str:username>",ProfileView.as_view())
]
