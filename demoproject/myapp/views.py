from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from myapp.forms import EmailLoginForm, ContactForm, CustomUserCreationForm
from django.views.decorators.csrf import csrf_exempt

def HomeView(request):
    return render(request, "myapp/home.html")


def AboutView(request):
    return render(request, "myapp/about.html")


def ContactView(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent successfully!")
            return redirect("contact")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = ContactForm()
    return render(request, "myapp/contact.html", {"form": form})

@csrf_exempt
def RegisterView(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Authenticate user using your email backend
            user = authenticate(request, username=user.email, password=form.cleaned_data['password1'])
            
            if user is not None:
                # Specify backend explicitly
                login(request, user, backend='myapp.backends.EmailBackend')
                messages.success(request, "Registration successful!")
                return redirect("profile")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = CustomUserCreationForm()
    return render(request, "myapp/register.html", {"form": form})

def LoginView(request):
    if request.method == "POST":
        form = EmailLoginForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Login successful!")
                return redirect("profile")
            else:
                messages.error(request, "Invalid email or password")
        else:
            messages.error(request, "Invalid email or password")
    else:
        form = EmailLoginForm()
    return render(request, "myapp/login.html", {"form": form})

@csrf_exempt
@login_required
def ProfileView(request):
    return render(request, "myapp/profile.html")
