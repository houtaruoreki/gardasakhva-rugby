"""
Views for გარდასახვა Rugby Team Website
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from .models import Match, Player, News, GalleryImage, Sponsor
from .forms import ContactForm


def home(request):
    """Homepage with hero section and upcoming fixtures"""
    # Get next 3 upcoming matches
    upcoming_matches = Match.objects.filter(
        status='upcoming',
        date__gte=timezone.now()
    ).order_by('date')[:3]

    # Get latest news
    latest_news = News.objects.filter(is_published=True)[:3]

    # Get sponsors for footer
    sponsors = Sponsor.objects.filter(is_active=True)

    context = {
        'upcoming_matches': upcoming_matches,
        'latest_news': latest_news,
        'sponsors': sponsors,
    }
    return render(request, 'rugby/home.html', context)


def matches(request):
    """All matches page - upcoming and past results"""
    # Get upcoming matches
    upcoming = Match.objects.filter(
        status='upcoming',
        date__gte=timezone.now()
    ).order_by('date')

    # Get past matches (completed)
    past = Match.objects.filter(
        status='completed'
    ).order_by('-date')[:20]  # Last 20 matches

    context = {
        'upcoming_matches': upcoming,
        'past_matches': past,
    }
    return render(request, 'rugby/matches.html', context)


def match_detail(request, match_id):
    """Individual match detail page"""
    match = get_object_or_404(Match, id=match_id)

    # Get related news for this match
    related_news = match.news_articles.filter(is_published=True)

    # Get photos from this match
    photos = match.photos.all()[:12]

    context = {
        'match': match,
        'related_news': related_news,
        'photos': photos,
    }
    return render(request, 'rugby/match_detail.html', context)


def team(request):
    """Team roster page with all players"""
    team_filter = request.GET.get('team', 'all')
    position_filter = request.GET.get('position', 'all')

    players = Player.objects.filter(is_active=True)

    # Filter by team
    if team_filter != 'all':
        players = players.filter(team=team_filter)

    # Filter by position
    if position_filter != 'all':
        players = players.filter(position=position_filter)

    # Group players by position for display
    forwards = players.filter(position__in=['prop', 'hooker', 'lock', 'flanker', 'number_eight']).order_by('jersey_number')
    backs = players.filter(position__in=['scrum_half', 'fly_half', 'center', 'wing', 'fullback']).order_by('jersey_number')

    context = {
        'forwards': forwards,
        'backs': backs,
        'team_filter': team_filter,
        'position_filter': position_filter,
    }
    return render(request, 'rugby/team.html', context)


def player_detail(request, player_id):
    """Individual player profile page"""
    player = get_object_or_404(Player, id=player_id)

    context = {
        'player': player,
    }
    return render(request, 'rugby/player_detail.html', context)


def news_list(request):
    """All news and announcements"""
    news = News.objects.filter(is_published=True)

    context = {
        'news_list': news,
    }
    return render(request, 'rugby/news_list.html', context)


def news_detail(request, slug):
    """Individual news article"""
    article = get_object_or_404(News, slug=slug, is_published=True)

    # Get related news (from same time period or related match)
    related_news = News.objects.filter(
        is_published=True
    ).exclude(id=article.id)[:3]

    context = {
        'article': article,
        'related_news': related_news,
    }
    return render(request, 'rugby/news_detail.html', context)


def gallery(request):
    """Photo gallery"""
    category_filter = request.GET.get('category', 'all')

    images = GalleryImage.objects.all()

    if category_filter != 'all':
        images = images.filter(category=category_filter)

    context = {
        'images': images,
        'category_filter': category_filter,
    }
    return render(request, 'rugby/gallery.html', context)


def sponsors_page(request):
    """Sponsors page"""
    sponsors = Sponsor.objects.filter(is_active=True)

    # Group by tier
    platinum = sponsors.filter(tier='platinum')
    gold = sponsors.filter(tier='gold')
    silver = sponsors.filter(tier='silver')
    bronze = sponsors.filter(tier='bronze')

    context = {
        'platinum': platinum,
        'gold': gold,
        'silver': silver,
        'bronze': bronze,
    }
    return render(request, 'rugby/sponsors.html', context)


def contact(request):
    """Contact form for youth enrollment and sponsors"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('contact')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ContactForm()

    context = {
        'form': form,
    }
    return render(request, 'rugby/contact.html', context)
