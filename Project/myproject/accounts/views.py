from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import SignupForm


# SignupView_____!

def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('home')
        return render(request, "accounts/signup.html")
    else:
            form = SignupForm()
            return render(request, "accounts/signup.html", {"form":form})


# loginView_____!

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        return render(request, "accounts/login.html")
    else:
            messages.error(request, "Invalid Credentials")
    return render(request, "accounts/login.html")


#logoutView_______!

@login_required
def logout_view(request):
    logout(request)
    return redirect("login")

# Protected View (Session Based) 
@login_required
def home_view(request):
    return render(request, "accounts/home.html")
