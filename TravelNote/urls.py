from django.urls import path
from . import views

urlpatterns = [
    path('', views.travel_list, name='travel_list'),
    path('travels/<int:travel_id>/', views.travel_details, name='travel_details'),
    path('create/', views.travel_create, name='travel_create'),
    path('travels/edit/<int:travel_id>/', views.travel_edit, name='travel_edit'),
    path('travels/delete/<int:travel_id>/', views.travel_delete, name='travel_delete'),
]