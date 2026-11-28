from django.urls import path
from . import views

urlpatterns = [path('', views.home, name="home"), path('table_insert/', views.table_insert, name="table_insert"),]