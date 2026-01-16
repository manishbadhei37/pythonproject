from django.shortcuts import redirect
from django.urls import path
from . import views

urlpatterns = [
    path('', lambda request: redirect('login')),  # 👈 HOME PAGE
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('activity/', views.activity, name='activity'),
    path('diet/', views.diet, name='diet'),
    path('sleep/', views.sleep, name='sleep'),
    path('logout/', views.user_logout, name='logout'),
    path('signup/', views.signup, name='signup'),

]
