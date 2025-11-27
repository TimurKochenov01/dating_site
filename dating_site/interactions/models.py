from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model() 

class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes_given')
    liked_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes_received')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'liked_user']
    
    def __str__(self):
        return f"{self.user} liked {self.liked_user}"

class Dislike(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='dislikes_given')
    disliked_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='dislikes_received')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'disliked_user']
    
    def __str__(self):
        return f"{self.user} disliked {self.disliked_user}"

class Match(models.Model):
    users = models.ManyToManyField(User, related_name='matches')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Match between {list(self.users.all())}"

class DateInvitation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ожидание'),
        ('accepted', 'Принято'),
        ('rejected', 'Отклонено'),
    ]
    
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_invitations')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_invitations')
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Invitation from {self.from_user} to {self.to_user}"