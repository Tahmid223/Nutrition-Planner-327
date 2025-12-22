from django.urls import path
from . import views

app_name = 'calculator'

urlpatterns = [
    path('', views.wizard_start, name='start'),
    path('step/<int:step>/', views.wizard_step, name='step'),
    path('results/', views.results_view, name='results'),
]
