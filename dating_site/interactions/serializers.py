from rest_framework import serializers
from .models import Like, Dislike, Match, DateInvitation
from users.serializers import UserProfileSerializer

class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ['id', 'user', 'liked_user', 'created_at']
        read_only_fields = ['user']

class DislikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dislike
        fields = ['id', 'user', 'disliked_user', 'created_at']
        read_only_fields = ['user']

class MatchSerializer(serializers.ModelSerializer):
    users = UserProfileSerializer(many=True, read_only=True)
    
    class Meta:
        model = Match
        fields = ['id', 'users', 'created_at']

class DateInvitationSerializer(serializers.ModelSerializer):
    from_user = UserProfileSerializer(read_only=True)
    to_user = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = DateInvitation
        fields = ['id', 'from_user', 'to_user', 'message', 'status', 'created_at']
        read_only_fields = ['from_user']