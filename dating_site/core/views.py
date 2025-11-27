from django.shortcuts import render
from django.views.generic import TemplateView

class HomeView(TemplateView):
    template_name = 'home.html'

class DiscoverView(TemplateView):
    template_name = 'profiles/discover.html'

class ProfileView(TemplateView):
    template_name = 'profiles/profile_detail.html'

class MatchesView(TemplateView):
    template_name = 'interactions/matches.html'