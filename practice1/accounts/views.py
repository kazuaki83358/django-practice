from django.shortcuts import render, redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages

def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = auth.authenticate(request, username=username, password=password)

        if user is not None:
            auth.login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('/')  
        else:
            messages.error(request, "Invalid username or password.")
            return render(request, 'login.html')

    return render(request, 'login.html')


def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        user_name = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, 'register.html')

        if User.objects.filter(username=user_name).exists():
            messages.error(request, "Username already taken!")
            return render(request, 'register.html')
        
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=user_name,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully!")
        return redirect('login')   # <-- FIXED HERE

    return render(request, 'register.html')

def logout_user(request):
    auth.logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('/')