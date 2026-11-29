from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rental_checkout/', views.rental_checkout, name='rental_checkout'),
    path('rental_turnin/', views.rental_turnin, name='rental_turnin'),
    path('rental_inventory/', views.rental_inventory, name='rental_inventory'),
    path('create_rental_equipment/', views.create_rental_equipment, name='create_rental_equipment'),
    path('delete_equipment/<int:equipment_id>/', views.delete_equipment, name='delete_equipment'),
    path('update_rental_equipment/', views.update_rental_equipment, name='update_rental_equipment'),
    path('client_information/', views.client_information, name='client_information'),
    path('rental_management/', views.rental_management, name='rental_management'),
    path('create_customer/', views.create_customer, name='create_customer'),
    path('delete_customer/<str:client_email>/', views.delete_customer, name='delete_customer'),
    path('update_customer/', views.update_customer, name='update_customer'),
    path('delete_rental/<int:rental_id>/', views.delete_rental, name='delete_rental'),
    path('rental_turnin/', views.rental_turnin, name='rental_turnin'),
]