from django.urls import path
from authApp.views import*


urlpatterns = [
    path('',user_register,name='register'),
    path("login/", user_login, name="login"),
    path("hom/", home_page, name="home"),
    path("logout/", logout_page, name="logout"),


]
