from django.db import models

class Vehicle(models.Model):
    vtypes = [
        ("bus","Bus"),
        ("van","Van"),
        ("pickup","Pickup"),
        ("saloon car","Saloon Car"),
        ("motorcycle","Motorcycle")
    ]

    ftypes =[
        ("diesel","Diesel"),
        ("petrol","Petrol")
    ]

    vechicle_id = models.CharField(max_length=100 , unique=True)
    reg_no = models.CharField(max_length=100, unique=True)
    vechicle_type = models.CharField(max_length=100, choices=vtypes)
    seating_capacity = models.PositiveIntegerField(verbose_name="Seating Capacity")
    fuel_type = models.CharField(max_length=100, choices=ftypes)
    assigned_faculty = models.CharField(max_length=100)
    current_mileage = models.PositiveIntegerField()



    def __str__(self):
        return f"{self.vechicle_id} - {self.assigned_faculty}"


class Driver(models.Model):
    Emp_Choices = [
        ("full-time","Full-time"),
        ("contract","Contract"),
        ("temporary","Temporary")
    ]

    Gender_Options = [
        ("Male","M"),
        ("Female","F")
    ]

    driver_id = models.CharField(max_length=100, unique=True)
    driver_full_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=20, choices=Gender_Options)
    license_no = models.CharField(max_length=20, unique=True)
    license_category = models.CharField(max_length=50)
    contact_information = models.CharField(max_length=50)
    employment_status = models.CharField(max_length=50, choices=Emp_Choices)

    def __str__(self):
        return f"{self.driver_full_name} - {self.employment_status}"

class Route(models.Model):
    route_id = models.CharField(max_length=100, unique=True)
    route_name = models.CharField(max_length=100)
    start_point = models.CharField(max_length=50)
    end_point = models.CharField(max_length=50)
    distance = models.PositiveIntegerField(verbose_name="Distance in KM")
    usual_duration = models.DurationField()

    def __str__(self):
        return f"{self.route_name} - {self.distance}"

class Trip(models.Model):
    trip_date = models.DateField()
    vechicle = models.ForeignKey(
        Vehicle,
        on_delete=models.PROTECT
    )
    driver = models.ForeignKey(
        Driver,
        on_delete=models.SET_NULL,
        null= True
    )
    route = models.ForeignKey(
        Route,
        on_delete= models.SET_NULL,
        null= True
    )
    departure_time = models.TimeField()
    expected_return_time = models.TimeField()
    purpose_of_trip = models.CharField(max_length=100, help_text="Academic trip, Faculty activity, Official errands, Student transport, etc")

    class Meta:
        unique_together = [
            ("vechicle", "trip_date", "departure_time", "expected_return_time"),
            ("driver", "trip_date", "departure_time", "expected_return_time")
        ]

    def __str__(self):
        return f"{self.trip_date} - {self.purpose_of_trip}"
