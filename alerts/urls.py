from django.urls import path
from . import views

app_name = 'alerts'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/earthquakes/', views.get_earthquake_data, name='earthquake_data'),
]
