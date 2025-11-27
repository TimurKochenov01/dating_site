from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', views.UserRegistrationView.as_view(), name='register'),
    path('profile/', views.UserProfileView.as_view(), name='profile'),
    path('photos/upload/', views.UserPhotoUploadView.as_view(), name='photo_upload'),
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('random-profile/', views.get_random_profile, name='random_profile'),
    path('view-history/', views.UserViewHistoryView.as_view(), name='view_history'),
]