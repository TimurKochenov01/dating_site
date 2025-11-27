from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

class CustomUser(AbstractUser):
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
        ('O', 'Другой'),
    ]
    
    STATUS_CHOICES = [
        ('looking', 'В поиске'),
        ('busy', 'Занят'),
        ('complicated', 'Все сложно'),
    ]
    
    PRIVACY_CHOICES = [
        ('public', 'Публичный'),
        ('private', 'Приватный'),
        ('friends_only', 'Только для друзей'),
    ]
    
    groups = models.ManyToManyField(
        Group,
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='customuser_set',
        related_query_name='user',
    )
    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='customuser_set', 
        related_query_name='user',
    )
    
    email = models.EmailField(unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    hobbies = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='looking')
    privacy_settings = models.CharField(max_length=20, choices=PRIVACY_CHOICES, default='public')
    likes_count = models.PositiveIntegerField(default=0)
    age = models.PositiveIntegerField(null=True, blank=True)
    city = models.CharField(max_length=100, blank=True)  
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

class UserPhoto(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='photos')
    photo = models.ImageField(upload_to='user_photos/')
    is_main = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if self.is_main:
            UserPhoto.objects.filter(user=self.user, is_main=True).update(is_main=False)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Photo of {self.user.email}"

class UserViewHistory(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='view_history')
    viewed_user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='viewed_by')
    viewed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'viewed_user']
    
    def __str__(self):
        return f"{self.user} viewed {self.viewed_user}"