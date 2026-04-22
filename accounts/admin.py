from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, EleveProfile, ProfesseurProfile, ParentProfile

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Rôle et Profil', {'fields': ('role', 'phone_number', 'profile_picture')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Rôle et Profil', {'fields': ('role', 'phone_number', 'profile_picture')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(EleveProfile)
admin.site.register(ProfesseurProfile)
admin.site.register(ParentProfile)
