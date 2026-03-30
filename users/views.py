from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required

User = get_user_model()


# 📝 REGISTER
def register_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name') 


        if not username or not password or not first_name or not last_name:
            return render(request, 'register.html', {
                'error': 'All fields are required'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'User already exists'
            })

        # ✅ CREATE USER
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        # ✅ ROLE LOGIC (ONLY HERE)
        if username.startswith("Admin_"):
            user.role = "ADMIN"
        elif username.startswith("Staff_"):
            user.role = "STAFF"
        else:
            user.role = "USER"

        user.save()

        return redirect('login')

    # ✅ GET request comes here safely
    return render(request, 'register.html')

@login_required
def edit_profile(request):

    user = request.user

    if request.method == "POST":

        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")

        if not first_name or not last_name:
            messages.error(
                request,
                "All fields are required"
            )
            return redirect("edit_profile")

        user.first_name = first_name
        user.last_name = last_name

        user.save()

        messages.success(
            request,
            "Profile updated successfully"
        )

        return redirect("profile")

    return render(
        request,
        "edit_profile.html",
        {"user": user}
    )


def redirect_user(user):

    if user.is_superuser or user.role == "ADMIN":
        return redirect('admin_dashboard')

    elif user.role == "STAFF":
        return redirect('staff_dashboard')

    else:
        return redirect('home')


# 🔐 LOGIN
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # 🔥 Correct Role Redirect
            if user.role == "ADMIN" or user.is_superuser:
                return redirect("admin_dashboard")

            elif user.role == "STAFF":
                return redirect("staff_dashboard")

            else:
                return redirect("home")

        else:
            messages.error(
                request,
                "Invalid username or password"
            )

    return render(
        request,
        "login.html"
    )


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return redirect('/')


@login_required
def profile(request):

    user = request.user

    context = {
        "user": user
    }

    return render(
        request,
        "profile.html",
        context
    )

# 🔑 FORGOT PASSWORD
def forgot_password(request):

    if request.method == "POST":

        username = request.POST.get("username")

        if not username:
            return render(
                request,
                "forgot_password.html",
                {"error": "Enter username"}
            )

        if not User.objects.filter(username=username).exists():

            return render(
                request,
                "forgot_password.html",
                {"error": "Username does not exist"}
            )

        # If username exists → go to reset page
        return redirect(
            "reset_password",
            username=username
        )

    return render(
        request,
        "forgot_password.html"
    )


# 🔐 RESET PASSWORD
def reset_password(request, username):

    try:
        user = User.objects.get(
            username=username
        )

    except User.DoesNotExist:

        return redirect("forgot_password")

    if request.method == "POST":

        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:

            return render(
                request,
                "reset_password.html",
                {
                    "error": "Passwords do not match",
                    "username": username
                }
            )

        if len(password1) < 6:

            return render(
                request,
                "reset_password.html",
                {
                    "error": "Password must be at least 6 characters",
                    "username": username
                }
            )

        # ✅ SET NEW PASSWORD
        user.set_password(password1)
        user.save()

        messages.success(
            request,
            "Password changed successfully"
        )

        return redirect("login")

    return render(
        request,
        "reset_password.html",
        {
            "username": username
        }
    )