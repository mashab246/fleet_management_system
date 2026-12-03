from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.decorators import login_required
from .forms import *

def index_view(request):
    return render(request, "home.html")

def list_vehicle_view(request):
    vehicles = Vehicle.objects.all()

    context = {
        "form": VehicleForm,
        "vehicles": vehicles
    }

    return render(request, "list_vehicle.html", context)

@login_required
def add_vehicle_view(request):
    message = ""

    if request.method == "POST":
        form = VehicleForm(request.POST)

        if form.is_valid():
            form.save()
            message = "Vechicle created and added successfully"
            return redirect("vehicle_page")
    else:
        form = VehicleForm()
        

    context = {
        "form": form,
        "msg": message
    }
    
    return render(request, "add_vehicles.html", context)

def edit_vehicle_view(request, pk):
    message = ""

    edit_vehicle = Vehicle.objects.get(pk=pk)

    if request.method == "POST":
        form = VehicleForm(request.POST, instance=edit_vehicle)

        if form.is_valid():
            form.save()
            message = "Vehicle edited successfully"
            return redirect("vehicle_page")
    else:
        form = VehicleForm(instance=edit_vehicle)

    context = {
        'vehicle_edit_form': form,
        'msg': message
    }
        
    return render(request, "vehicle_edit.html", context)

def delete_vehicle_view(request, pk):
    message = ""

    vehicle_delete = Vehicle.objects.get(pk=pk)

    if request.method == "POST":
        vehicle_delete.delete()
        message = "Vehicle deleted successfully"
        return redirect("vehicle_page")

    context = {
        "Vehicle": vehicle_delete,
        "msg": message
    }

    return render(request, "delete_vehicle.html", context)

def list_driver_view(request):
    drivers = Driver.objects.all()
    
    context = {
        "form": DriverForm,
        "drivers": drivers
    }
    
    return render(request, "list_drivers.html", context)
   

def add_driver_view(request):
    return

def edit_driver_view(request, pk):
    message = ""

    edit_driver = Driver.objects.get(pk=pk)

    if request.method == "POST":
        form = DriverForm(request.POST, instance=edit_driver)

        if form.is_valid():
            form.save()
            message = "Driver updated successfully"
            return redirect("driver_edit_page")
    else:
        form = DriverForm(instance=edit_driver)

    context ={
        'driver_edit_form': form,
        'msg': message
    }

    return render(request, "driver_edit.html", context)

def delete_driver_view(request):
    return

def list_routes_view(request):
    routes = Route.objects.all()
    
    context = {
        "form": RouteForm,
        "routes": routes
    }

    return render(request, "list_routes.html", context)
  

def add_routes_view(request):
    return

def edit_routes_view(request, pk):
    message = ""
    
    edit_route = Route.objects.get(pk=pk)

    if request.method == "POST":
        form = RouteForm(request.POST, instance=edit_route)

        if form.is_valid():
            form.save()
            message = "Route updated successfully"
            return redirect("route_edit_page")
    else:
        form = RouteForm(instance=edit_route)

    context ={
        'route_edit_form': form,
        'msg': message
    }

    return render(request, "routes_edit.html", context)
  

def delete_routes_view(request):
    return

def list_trips_view(request):
    trips = Trip.objects.all()
    
    context = {
        "form": TripForm,
        "trips": trips
    }

    return render(request, "list_trips.html", context)

def add_trips_view(request):
    return

def edit_trips_view(request, pk):
    message = ""
    
    edit_trips = Trip.objects.get(pk=pk)

    if request.method == "POST":
        form = TripForm(request.POST, instance=edit_trips)

        if form.is_valid():
            form.save()
            message = "Driver updated successfully"
            return redirect("trip_edit_page")
    else:
        form = TripForm(instance=edit_trips)

    context ={
        'trip_edit_form': form,
        'msg': message
    }

    return render(request, "trips_edit.html", context)


def delete_trips_view(request):
    return


def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    context = {
        'form': form
    }

    return render(request, 'register.html', context)