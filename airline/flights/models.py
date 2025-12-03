from django.db import models

# Create your models here.
class Airport(models.Model):
    code = models.CharField(max_length=3) 
    city = models.CharField(max_length=64) 
    
    def __str__(self):
        return f"{self.city} ({self.code})"

class Flight(models.Model):
    # origin = models.CharField(max_length=64)
    # destination = models.CharField(max_length=64)
    origin = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name="departures")
    destination = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name="arrivals")
    duration = models.IntegerField()

    def __str__(self):
        return f"{self.id}: {self.origin} to {self.destination}"
    
    # new Lecture7
    def is_valid_flight(self):
        return self.origin != self.destination and self.duration > 0
    # new Lecture7

class Passenger(models.Model):
    # f_name = models.CharField(max_length=64)
    # l_name = models.CharField(max_length=64)
    first = models.CharField(max_length=64)
    last = models.CharField(max_length=64)
    flights = models.ManyToManyField(Flight, blank=True, related_name="passengers")
    
    def __str__(self):
        # return f"{self.f_name} {self.l_name}"
        return f"{self.first} {self.last}"