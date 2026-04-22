from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', auth_views.login_view, name='home'),  # Page d'accueil = login
    path('accounts/', include('accounts.urls')),
    path('proviseur/', include('dashboards.urls.proviseur_urls')),
    path('censeur/', include('dashboards.urls.censeur_urls')),
    path('surveillant/', include('dashboards.urls.surveillant_urls')),
    path('professeur/', include('dashboards.urls.professeur_urls')),
    path('eleve/', include('dashboards.urls.eleve_urls')),
    path('parent/', include('dashboards.urls.parent_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
