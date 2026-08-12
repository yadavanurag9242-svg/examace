from django.shortcuts import render, redirect
from .forms import UserRegisterForm
from django.contrib.auth.views import LoginView
from .forms import LoginForm



def register(request):

    if request.method == "POST":
        form = UserRegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = UserRegisterForm()

    return render(request, "accounts/register.html", {"form": form})

class StudentLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm