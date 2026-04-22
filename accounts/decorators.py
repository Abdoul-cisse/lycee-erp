from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def role_required(*roles):
    """
    Décorateur pour protéger une vue selon le rôle de l'utilisateur.
    Usage: @role_required('PROVISEUR', 'CENSEUR')
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, "Vous devez être connecté pour accéder à cette page.")
                return redirect('login')
            if request.user.role not in roles:
                messages.error(request, "Accès refusé. Vous n'avez pas les permissions nécessaires.")
                return redirect('login')
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator
