
from django.urls import path
from . import views


urlpatterns = [
    path('', views.loginPage, name='login'),
    path('signupPage/', views.signupPage, name='signupPage'),
    path('logout/', views.logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profilePage, name = "profile"),
    

]
