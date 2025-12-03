from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def index(req):
    if not req.user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))  
    return render(req, "users/user.html")     
    
def login_view(req):
    if req.method == "POST":
        usrn = req.POST["username"]
        pwd = req.POST["password"]
        user = authenticate(req, username=usrn, password=pwd)
        if user is not None:
            login(req, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(req, "users/login.html", {
                "message": "Invalid credentials."
            })
    else:
        return render(req, "users/login.html")

def logout_view(req):
    logout(req)
    return render(req, "users/login.html", {
        "message": "Logged out."
    })