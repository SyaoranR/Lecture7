from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse

from .models import Flight, Passenger

# Create your views here.
def index(req):
    return render(req, "flights/index.html", {
        "flights": Flight.objects.all()
    })

def flight(req, flight_id):
    flight =Flight.objects.get(pk=flight_id)
    return render(req, "flights/flight.html", {
        "flight": flight,
        "passengers": flight.passengers.all(),
        "non_passengers": Passenger.objects.exclude(flights=flight).all()
    })

def book(req, flight_id):
     if req.method == "POST":
        flight = Flight.objects.get(pk=flight_id)
        passenger = Passenger.objects.get(pk=int(req.POST["passenger"]))
        passenger.flights.add(flight)
        # name of view, and args of id to redirect
        return HttpResponseRedirect(reverse("flight", args=(flight.id, )))