"""
URL patterns for გარდასახვა Rugby Team Website
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('matches/', views.matches, name='matches'),
    path('matches/<int:match_id>/', views.match_detail, name='match_detail'),
    path('team/', views.team, name='team'),
    path('team/<int:player_id>/', views.player_detail, name='player_detail'),
    path('news/', views.news_list, name='news_list'),
    path('news/<slug:slug>/', views.news_detail, name='news_detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('sponsors/', views.sponsors_page, name='sponsors'),
    path('contact/', views.contact, name='contact'),
]
