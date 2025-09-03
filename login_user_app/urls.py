from django.contrib import admin
from django.urls import path,include
from login_user_app import views

urlpatterns = [
    path('',views.index,name='index'),
    path('login/',views.login_usr,name='login'),
    path('logout/',views.logout_usr,name='logout'),
    path('register/',views.register_usr,name='register'),
    path('forgot_password/',views.forgot_password,name='forgot_password'),
    path('reset_password/<str:username>/',views.reset_password,name='reset_password'),
]
