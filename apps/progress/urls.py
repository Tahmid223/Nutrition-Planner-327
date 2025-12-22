from django.urls import path
from . import views

app_name = 'progress'

urlpatterns = [
    path('', views.progress_view, name='view'),
    path('log/', views.log_weight_view, name='log'),
    path('history/', views.history_view, name='history'),
    path('export/', views.export_data_view, name='export'),
]
