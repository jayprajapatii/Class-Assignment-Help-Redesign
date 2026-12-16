
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from .forms import UserRegisterForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect("learners:user_dashboard")

    if request.method == "POST":
        form = UserRegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                "Registration successful. Welcome!"
            )

            return redirect("learners:user_dashboard")
    else:
        form = UserRegisterForm()

    return render(
        request,
        "learners/register.html",
        {"form": form}
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect("learners:user_dashboard")

    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(request, "Login successful.")

            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)

            return redirect("learners:user_dashboard")
        else:
            messages.error(
                request,
                "Invalid username or password."
            )
    else:
        form = AuthenticationForm()

    return render(
        request,
        "learners/login.html",
        {"form": form}
    )


@login_required(login_url="learners:login")
def user_dashboard(request):
    return render(
        request,
        "learners/dashboard.html"
    )


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have logged out successfully.")
        return redirect("learners:login")

    return redirect("learners:user_dashboard")
