from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django.db.models import Q
from django.contrib.auth import get_user_model
from .models import CustomUser, UserPhoto, UserViewHistory
from .serializers import (UserRegistrationSerializer, UserProfileSerializer, 
                         UserPhotoSerializer, UserViewHistorySerializer)

User = get_user_model()

class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]

class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserProfileSerializer
    
    def get_object(self):
        return self.request.user

class UserPhotoUploadView(generics.CreateAPIView):
    serializer_class = UserPhotoSerializer
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class UserListView(generics.ListAPIView):
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        queryset = User.objects.exclude(id=user.id)
        
    
        gender = self.request.query_params.get('gender')
        if gender:
            queryset = queryset.filter(gender=gender)
        
        min_age = self.request.query_params.get('min_age')
        max_age = self.request.query_params.get('max_age')
        if min_age:
            queryset = queryset.filter(age__gte=min_age)
        if max_age:
            queryset = queryset.filter(age__lte=max_age)
        
        city = self.request.query_params.get('city')
        if city:
            queryset = queryset.filter(city__icontains=city)
        
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        return queryset

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def get_random_profile(request):
    from django.db.models import Count
    
    user = request.user
    viewed_users = UserViewHistory.objects.filter(user=user).values_list('viewed_user_id', flat=True)
    liked_users = Like.objects.filter(user=user).values_list('liked_user_id', flat=True)
    disliked_users = Dislike.objects.filter(user=user).values_list('disliked_user_id', flat=True)
    
    excluded_users = list(viewed_users) + list(liked_users) + list(disliked_users) + [user.id]
    
    random_user = User.objects.exclude(id__in=excluded_users).order_by('?').first()
    
    if random_user:
    
        UserViewHistory.objects.get_or_create(user=user, viewed_user=random_user)
        serializer = UserProfileSerializer(random_user)
        return Response(serializer.data)
    
    return Response({"detail": "Нет подходящих пользователей"}, status=status.HTTP_404_NOT_FOUND)

class UserViewHistoryView(generics.ListAPIView):
    serializer_class = UserViewHistorySerializer
    
    def get_queryset(self):
        return UserViewHistory.objects.filter(user=self.request.user).order_by('-viewed_at')