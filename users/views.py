from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import SignUpForm
from events.models import Event, Booking


# 🔐 Signup View
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully. Please login.')
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})


# 🔐 Login View
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')  # 👈 Now redirects to dashboard
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})
    return render(request, 'login.html')


# 🔐 Logout
def logout_view(request):
    logout(request)
    return redirect('login')


# 🌐 Public Home View (for unauthenticated users)
def home_view(request):
    events = Event.objects.all()
    return render(request, 'home.html', {'events': events})


# 📊 Dashboard View (for logged-in users only)
@login_required
def dashboard_view(request):
    events = Event.objects.all()
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {
        'events': events,
        'bookings': bookings
    })
