from django.urls import path
from . import views

app_name = 'admindash'

urlpatterns = [
    path('', views.admin_dashboard, name='dashboard'),
    path('users/', views.users_management, name='users'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('content/', views.content_management, name='content'),
]
