from django.shortcuts import redirect

def allowed_roles(roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):

            if request.user.is_authenticated:

                if request.user.groups.filter(name__in=roles).exists():
                    return view_func(request, *args, **kwargs)

                else:
                    return redirect('/')

            return redirect('/users/login')

        return wrapper
    return decorator