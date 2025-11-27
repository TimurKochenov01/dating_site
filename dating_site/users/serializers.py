from django.contrib.auth import get_user_model
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import UserPhoto, UserViewHistory

User = get_user_model() 

class UserPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserPhoto
        fields = ['id', 'photo', 'is_main', 'uploaded_at']

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['email', 'username', 'password', 'password2', 'gender', 'age', 'city']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Пароли не совпадают"})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user

class UserProfileSerializer(serializers.ModelSerializer):
    photos = UserPhotoSerializer(many=True, read_only=True)
    
    class Meta:
        model = User 
        fields = ['id', 'email', 'username', 'gender', 'age', 'city', 
                 'hobbies', 'status', 'privacy_settings', 'likes_count', 'photos']
        read_only_fields = ['email', 'likes_count']

class UserViewHistorySerializer(serializers.ModelSerializer):
    viewed_user = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = UserViewHistory
        fields = ['viewed_user', 'viewed_at']