from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def register_page(request):
    error = ''

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            error = 'Passwords do not match.'
        elif len(password) < 8:
            error = 'Password must be at least 8 characters.'
        elif User.objects.filter(username=username).exists():
            error = 'That username is already taken.'
        elif User.objects.filter(email=email).exists():
            error = 'That email is already registered.'
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=full_name,
            )
            return redirect('login')

    return render(request, 'accounts/register.html', {'error': error})


def login_page(request):
    error = ''

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Django logs in with a username, so first find the user by email
        found_user = User.objects.filter(email=email).first()

        if found_user is None:
            error = 'Invalid email or password.'
        else:
            user = authenticate(request, username=found_user.username, password=password)

            if user is None:
                error = 'Invalid email or password.'
            else:
                login(request, user)
                return redirect('dashboard')

    return render(request, 'accounts/login.html', {'error': error})


@login_required
def dashboard_page(request):
    return render(request, 'accounts/dashboard.html')


def logout_page(request):
    logout(request)
    return redirect('login')