from django import forms
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = "__all__"

class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = "__all__"

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = "__all__"

class TripForm(forms.ModelForm):
    class Meta:
        model = Trip
        fields = "__all__"


class RegisterForm(UserCreationForm):

    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
