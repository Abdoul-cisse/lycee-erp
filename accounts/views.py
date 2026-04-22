from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

ROLE_REDIRECT_MAP = {
    'PROVISEUR': 'proviseur_dashboard',
    'CENSEUR': 'censeur_dashboard',
    'SURVEILLANT': 'surveillant_dashboard',
    'PROFESSEUR': 'professeur_dashboard',
    'ELEVE': 'eleve_dashboard',
    'PARENT': 'parent_dashboard',
}

def login_view(request):
    if request.user.is_authenticated:
        return redirect(ROLE_REDIRECT_MAP.get(request.user.role, 'login'))

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            redirect_url = ROLE_REDIRECT_MAP.get(user.role, 'login')
            return redirect(redirect_url)
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')
