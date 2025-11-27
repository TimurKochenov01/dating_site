from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.db import transaction
from .models import Like, Dislike, Match, DateInvitation
from .serializers import LikeSerializer, DislikeSerializer, MatchSerializer, DateInvitationSerializer
from users.models import CustomUser

class LikeCreateView(generics.CreateAPIView):
    serializer_class = LikeSerializer
    
    def perform_create(self, serializer):
        with transaction.atomic():
            liked_user_id = self.request.data.get('liked_user')
            liked_user = CustomUser.objects.get(id=liked_user_id)
            
            
            like = serializer.save(user=self.request.user, liked_user=liked_user)
            
            
            liked_user.likes_count += 1
            liked_user.save()
            
            
            mutual_like = Like.objects.filter(
                user=liked_user, 
                liked_user=self.request.user
            ).exists()
            
            if mutual_like:
                match, created = Match.objects.get_or_create()
                match.users.add(self.request.user, liked_user)

class DislikeCreateView(generics.CreateAPIView):
    serializer_class = DislikeSerializer
    
    def perform_create(self, serializer):
        disliked_user_id = self.request.data.get('disliked_user')
        disliked_user = CustomUser.objects.get(id=disliked_user_id)
        serializer.save(user=self.request.user, disliked_user=disliked_user)

class LikeListView(generics.ListAPIView):
    serializer_class = LikeSerializer
    
    def get_queryset(self):
        return Like.objects.filter(user=self.request.user)

class DislikeListView(generics.ListAPIView):
    serializer_class = DislikeSerializer
    
    def get_queryset(self):
        return Dislike.objects.filter(user=self.request.user)

class MatchListView(generics.ListAPIView):
    serializer_class = MatchSerializer
    
    def get_queryset(self):
        return Match.objects.filter(users=self.request.user)

class DateInvitationCreateView(generics.CreateAPIView):
    serializer_class = DateInvitationSerializer
    
    def perform_create(self, serializer):
        to_user_id = self.request.data.get('to_user')
        to_user = CustomUser.objects.get(id=to_user_id)
        
        
        mutual_like = Like.objects.filter(
            user=self.request.user,
            liked_user=to_user
        ).exists() and Like.objects.filter(
            user=to_user,
            liked_user=self.request.user
        ).exists()
        
        if not mutual_like:
            raise serializers.ValidationError("Приглашение можно отправить только взаимолайкнувшим пользователям")
        
        serializer.save(from_user=self.request.user, to_user=to_user)

class DateInvitationListView(generics.ListAPIView):
    serializer_class = DateInvitationSerializer
    
    def get_queryset(self):
        return DateInvitation.objects.filter(to_user=self.request.user)