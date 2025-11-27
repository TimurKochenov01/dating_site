from django.urls import path
from . import views

urlpatterns = [
    path('like/', views.LikeCreateView.as_view(), name='like'),
    path('dislike/', views.DislikeCreateView.as_view(), name='dislike'),
    path('likes/', views.LikeListView.as_view(), name='like_list'),
    path('dislikes/', views.DislikeListView.as_view(), name='dislike_list'),
    path('matches/', views.MatchListView.as_view(), name='match_list'),
    path('invitations/', views.DateInvitationCreateView.as_view(), name='create_invitation'),
    path('received-invitations/', views.DateInvitationListView.as_view(), name='received_invitations'),
]