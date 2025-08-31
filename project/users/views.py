from django.shortcuts import render

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


# Create your views here.
def register_view(request):
    form = UserCreationForm()
    return render(request, "register.html", {"form": form})


def login_view(request):
    form = AuthenticationForm()
    return render(request, "login.html", {"form": form})


def reset_view(request):
    return render(request, "reset.html")
