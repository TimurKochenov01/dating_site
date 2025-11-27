from django.contrib import admin
from .models import Like, Dislike, Match, DateInvitation

admin.site.register(Like)
admin.site.register(Dislike)
admin.site.register(Match)
admin.site.register(DateInvitation)