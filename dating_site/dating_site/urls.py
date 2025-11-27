from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from core.views import HomeView, DiscoverView, ProfileView, MatchesView 

schema_view = get_schema_view(
    openapi.Info(
        title="Dating Platform API",
        default_version='v1',
        description="API для платформы знакомств",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('discover/', DiscoverView.as_view(), name='discover'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('matches/', MatchesView.as_view(), name='matches'),
    
    path('admin/', admin.site.urls),
    path('api/auth/', include('rest_framework.urls')),
    path('api/', include('users.urls')),
    path('api/', include('interactions.urls')),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)