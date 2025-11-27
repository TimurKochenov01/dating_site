from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model
from .models import UserPhoto, UserViewHistory

User = get_user_model()

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['email', 'username', 'gender', 'age', 'city', 'status', 'is_staff']
    list_filter = ['gender', 'status', 'is_staff', 'is_active']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('gender', 'age', 'city', 'hobbies', 'status', 'privacy_settings', 'likes_count')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('email', 'gender', 'age', 'city')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(UserPhoto)
admin.site.register(UserViewHistory)