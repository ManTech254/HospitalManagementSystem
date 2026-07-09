from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.
def index(request):
    return render(request, 'hospital/index.html')

@login_required
def dashboard(request):
    return render(
        request,
        "hospital/dashboard.html"
    )

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user:
            login(request, user)
            return redirect("dashboard")
        messages.error(
            request,
            "Invalid username or password."
        )
    return render(
        request,
        "hospital/login.html"
    )

def logout_view(request):
    logout(request)
    return redirect("login")