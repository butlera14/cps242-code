from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rental_checkout/', views.rental_checkout, name='rental_checkout'),
    path('rental_turnin/', views.rental_turnin, name='rental_turnin'),
    path('rental_inventory/', views.rental_inventory, name='rental_inventory'),
]