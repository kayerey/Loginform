from django.urls import path

from . import views

urlpatterns = [
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('dashboard/', views.dashboard_page, name='dashboard'),
    path('logout/', views.logout_page, name='logout'),
]