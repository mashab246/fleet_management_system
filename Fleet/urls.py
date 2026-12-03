"""
URL configuration for Fleet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from fleet_system.views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/',auth_views.LoginView.as_view(template_name ="login.html"), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', register, name='register_page'),
    path('', index_view, name="home_page"),
    path('vehicles/', list_vehicle_view, name="vehicle_page"),
    path('drivers/', list_driver_view, name="driver_page"),
    path('routes/', list_routes_view, name="route_page"),
    path('trips/', list_trips_view, name="trip_page"),
    path('add_vehicles/', add_vehicle_view, name="add_vehicle_page"),
    path('add_drivers/', add_driver_view, name="add_driver_page"),
    path('add_routes/', add_routes_view, name="add_route_page"),
    path('add_trips/', add_trips_view, name="add_trip_page"),
    path('vehicles/<int:pk>/edit', edit_vehicle_view, name="vehicle_edit_page"),
    path('drivers/<int:pk>/edit', edit_driver_view, name="driver_edit_page"),
    path('routes/<int:pk>/edit', edit_routes_view, name="route_edit_page"),
    path('vehicles/<int:pk>/edit', edit_vehicle_view, name="vehicle_edit_page"),
    path('vehicles/<int:pk>/delete', delete_vehicle_view, name="delete_vehicle_page"),
    path('drivers/<int:pk>/delete', delete_driver_view, name="delete_driver_page"),
    path('routes/<int:pk>/delete', delete_routes_view, name="delete_route_page"),
    path('trips/<int:pk>/delete', delete_trips_view, name="delete_trip_page"),
]
