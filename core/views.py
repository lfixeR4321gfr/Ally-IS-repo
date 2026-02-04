from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import UserRegisterForm, BookingForm
from .models import Tour, Booking


# -----------------------------
# Home
# -----------------------------
def home(request):
    return render(request, 'core/home.html')


# -----------------------------
# Available Tours (LOGIN REQUIRED)
# -----------------------------
@login_required
def available_tours(request):
    tours = Tour.objects.filter(available_slots__gt=0)
    return render(request, 'core/available_tours.html', {
        'tours': tours
    })


# -----------------------------
# User Registration
# -----------------------------
def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()

            messages.success(
                request,
                'Registration successful! You can now log in.'
            )
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'core/register.html', {
        'form': form
    })


# -----------------------------
# User Login
# -----------------------------
def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username_or_email,
            password=password
        )

        # Allow login with email
        if not user:
            try:
                u = User.objects.get(email=username_or_email)
                user = authenticate(
                    request,
                    username=u.username,
                    password=password
                )
            except User.DoesNotExist:
                user = None

        if user:
            login(request, user)
            return redirect('available_tours')
        else:
            messages.error(
                request,
                'Invalid username/email or password.'
            )

    return render(request, 'core/login.html')


# -----------------------------
# User Logout
# -----------------------------
@login_required
def logout_view(request):
    logout(request)
    return redirect('home')


# -----------------------------
# Book Tour
# -----------------------------
@login_required
def book_tour(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)

    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.client = request.user
            booking.tour = tour

            # Validate available slots
            if booking.number_of_people > tour.available_slots:
                form.add_error(
                    'number_of_people',
                    'Not enough available slots.'
                )
            else:
                # Reduce slots
                tour.available_slots -= booking.number_of_people
                tour.save()

                booking.save()

                messages.success(
                    request,
                    'Booking successful!'
                )
                return redirect('dashboard')
    else:
        form = BookingForm()

    return render(request, 'core/booking.html', {
        'form': form,
        'tour': tour
    })


# -----------------------------
# User Dashboard
# -----------------------------
@login_required
def dashboard(request):
    bookings = Booking.objects.filter(
        client=request.user
    ).select_related('tour')

    return render(request, 'core/dashboard.html', {
        'bookings': bookings
    })





"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import UserRegisterForm, BookingForm
from .models import Tour, Booking


# -----------------------------
# Home
# -----------------------------
def home(request):
    return render(request, 'core/home.html')


# -----------------------------
# Available Tours (PRIVATE PAGE)
# -----------------------------
@login_required
def available_tours(request):
    tours = Tour.objects.filter(available_slots__gt=0)
    return render(request, 'core/available_tours.html', {'tours': tours})


# -----------------------------
# User Registration
# -----------------------------
def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'core/register.html', {'form': form})


# -----------------------------
# User Login
# -----------------------------
def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username_or_email, password=password)

        if not user:
            try:
                u = User.objects.get(email=username_or_email)
                user = authenticate(request, username=u.username, password=password)
            except User.DoesNotExist:
                user = None

        if user:
            login(request, user)
            return redirect('available_tours')
        else:
            messages.error(request, 'Invalid username/email or password.')

    return render(request, 'core/login.html')


# -----------------------------
# User Logout
# -----------------------------
def logout_view(request):
    logout(request)
    return redirect('home')


# -----------------------------
# Book Tour
# -----------------------------
@login_required
def book_tour(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.client = request.user
            booking.tour = tour

            if booking.number_of_people > tour.available_slots:
                form.add_error(
                    'number_of_people',
                    'Not enough available slots'
                )
            else:
                tour.available_slots -= booking.number_of_people
                tour.save()
                booking.save()

                messages.success(request, 'Booking successful!')
                #return redirect('dashboard')
                return redirect('available_tours')
    else:
        form = BookingForm()

    return render(request, 'core/booking.html', {
        'form': form,
        'tour': tour
    })


# -----------------------------
# User Dashboard
# -----------------------------
@login_required
def dashboard(request):
    bookings = Booking.objects.filter(client=request.user)
    return render(request, 'core/dashboard.html', {'bookings': bookings})
"""