from django.urls import path
from . import views

urlpatterns = [path('', views.home, name="home"),
               path(r'process_data/', views.process_data, name='process_data'),]