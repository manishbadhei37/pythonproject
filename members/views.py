from django.shortcuts import render, redirect
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from .models import Profile
from django.contrib.auth import login
from .forms import SignupForm
from .forms import ActivityForm
from django.contrib.auth.decorators import login_required
from datetime import date
from .models import Activity, Sleep
from datetime import date
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.db import models
from .models import Sleep
from .forms import SleepForm


@login_required
def sleep(request):
    if request.method == "POST":
        form = SleepForm(request.POST)
        if form.is_valid():
            sleep = form.save(commit=False)
            sleep.user = request.user
            sleep.save()
            return redirect('sleep')
    else:
        form = SleepForm()

    sleep_records = Sleep.objects.filter(user=request.user)

    return render(request, 'sleep.html', {
        'form': form,
        'sleep_records': sleep_records
    })



@login_required
def dashboard(request):
    today = date.today()

    activities = Activity.objects.filter(
        user=request.user,
        date=today
    )

    sleep = Sleep.objects.filter(
        user=request.user,
        date=today
    ).first()

    warnings = []

    # Sleep check
    if not sleep or sleep.hours < 7:
        warnings.append("You are not getting enough sleep")

    # Activity calculations
    walking = activities.filter(
        activity_type='Walking'
    ).aggregate(Sum('duration'))['duration__sum'] or 0

    running = activities.filter(
        activity_type='Running'
    ).aggregate(Sum('duration'))['duration__sum'] or 0

    yoga = activities.filter(
        activity_type='Yoga'
    ).aggregate(Sum('duration'))['duration__sum'] or 0

    if walking < 30:
        warnings.append("Walking duration is too low")

    if running < 20:
        warnings.append("Running duration is too low")

    if yoga < 20:
        warnings.append("Yoga duration is too low")

    return render(request, 'dashboard.html', {
        'sleep_hours': sleep.hours if sleep else 0,
        'walking': walking,
        'running': running,
        'yoga': yoga,
        'warnings': warnings,
    })

def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)   # auto login
            return redirect('profile')  # first time fill profile
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')





@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'profile.html', {'form': form})

@login_required
def activity(request):
    if request.method == "POST":
        form = ActivityForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.user = request.user   # important!
            activity.save()
    else:
        form = ActivityForm()

    activities = Activity.objects.filter(user=request.user)

    return render(request, 'activity.html', {
        'form': form,
        'activities': activities
    })


def diet(request):
    return render(request, 'diet.html')

def user_logout(request):
    logout(request)
    return redirect('login')
