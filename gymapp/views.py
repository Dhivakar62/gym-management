

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from .models import Package, Booking,Payment
import qrcode
from io import BytesIO
import base64

def home(request):
    packages = Package.objects.all()
    return render(request, 'home.html', {'packages': packages})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, 'Registration Successful!')
        return redirect('login')
    return render(request, 'register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def profile(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'profile.html', {'bookings': bookings})

@login_required(login_url='login')
def book_package(request, package_id):
    package = Package.objects.get(id=package_id)

    if request.method == "POST":
        payment_type = request.POST.get('payment_type')
        payment_status = request.POST.get('payment_status', 'Full Payment')  # default
        amount_paid = request.POST.get('payment')

        # Step 1: Create Booking
        booking = Booking.objects.create(
            user=request.user,
            package=package
        )

        # Step 2: Create Payment
        is_paid = (payment_status == "Full Payment")

        payment = Payment.objects.create(
            booking=booking,
            payment_type=payment_type,
            payment_status=payment_status,
            amount_paid=amount_paid,
            is_paid=is_paid
        )

        # Step 3: If Net Banking → QR code
        if payment_type == "Net Banking":
            qr_data = f"Pay ₹{amount_paid} to Gym UPI ID"
            qr = qrcode.make(qr_data)
            buffer = BytesIO()
            qr.save(buffer, format="PNG")
            img_str = base64.b64encode(buffer.getvalue()).decode()

            return render(request, 'net_qr_payment.html', {
                'qr_image': img_str,
                'amount': amount_paid
            })

        messages.success(request, "Booking successful.")
        return redirect('profile')

    return render(request, 'book_package.html', {'package': package})

@login_required
def confirm_net_payment(request, payment_id):
    payment = Payment.objects.get(id=payment_id)
    payment.is_paid = True
    payment.save()
    messages.success(request, "Payment confirmed. Booking completed.")
    return redirect('profile')

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)
            messages.success(request, 'Password changed successfully.')
            return redirect('profile')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'change_password.html', {'form': form})

@login_required
def booking_history(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    return render(request, 'booking_history.html', {'bookings': bookings})
def package_detail(request, package_id):
    package = Package.objects.get(id=package_id)
    return render(request, 'package_detail.html', {'package': package})
