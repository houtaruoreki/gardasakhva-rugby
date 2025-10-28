"""
Database models for გარდასახვა Rugby Team Website
"""
from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator


class Match(models.Model):
    """Model for rugby matches - both upcoming and past results"""

    MATCH_STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    TEAM_CHOICES = [
        ('senior', 'Senior Team'),
        ('youth', 'Youth Team'),
    ]

    team = models.CharField(max_length=20, choices=TEAM_CHOICES, default='senior')
    opponent = models.CharField(max_length=200)
    date = models.DateTimeField()
    location = models.CharField(max_length=300)
    status = models.CharField(max_length=20, choices=MATCH_STATUS_CHOICES, default='upcoming')

    # Scores (only for completed matches)
    home_score = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(0)])
    away_score = models.IntegerField(null=True, blank=True, validators=[MinValueValidator(0)])
    is_home_match = models.BooleanField(default=True, help_text="Is this a home match?")

    # Additional info
    competition = models.CharField(max_length=200, blank=True, help_text="e.g., League, Cup, Friendly")
    match_report = models.TextField(blank=True, help_text="Post-match report or preview")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']
        verbose_name_plural = "Matches"

    def __str__(self):
        return f"{self.get_team_display()} vs {self.opponent} - {self.date.strftime('%Y-%m-%d')}"

    @property
    def is_upcoming(self):
        return self.status == 'upcoming' and self.date >= timezone.now()

    @property
    def final_score(self):
        if self.status == 'completed' and self.home_score is not None and self.away_score is not None:
            if self.is_home_match:
                return f"{self.home_score} - {self.away_score}"
            else:
                return f"{self.away_score} - {self.home_score}"
        return "TBD"


class Player(models.Model):
    """Model for rugby team players"""

    POSITION_CHOICES = [
        # Forwards
        ('prop', 'Prop'),
        ('hooker', 'Hooker'),
        ('lock', 'Lock'),
        ('flanker', 'Flanker'),
        ('number_eight', 'Number 8'),
        # Backs
        ('scrum_half', 'Scrum-half'),
        ('fly_half', 'Fly-half'),
        ('center', 'Center'),
        ('wing', 'Wing'),
        ('fullback', 'Fullback'),
    ]

    TEAM_CHOICES = [
        ('senior', 'Senior Team'),
        ('youth', 'Youth Team'),
    ]

    # Basic info
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    jersey_number = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(99)])
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    team = models.CharField(max_length=20, choices=TEAM_CHOICES, default='senior')

    # Profile
    photo = models.ImageField(upload_to='players/', blank=True, null=True)
    date_of_birth = models.DateField(null=True, blank=True)
    height = models.IntegerField(null=True, blank=True, help_text="Height in cm")
    weight = models.IntegerField(null=True, blank=True, help_text="Weight in kg")
    bio = models.TextField(blank=True, help_text="Player biography")

    # Statistics
    matches_played = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    tries = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    conversions = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    penalties = models.IntegerField(default=0, validators=[MinValueValidator(0)])

    # Status
    is_active = models.BooleanField(default=True, help_text="Currently in the squad?")
    joined_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['jersey_number']
        unique_together = ['jersey_number', 'team']

    def __str__(self):
        return f"#{self.jersey_number} {self.first_name} {self.last_name} ({self.get_team_display()})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def total_points(self):
        """Calculate total points scored"""
        return (self.tries * 5) + (self.conversions * 2) + (self.penalties * 3)


class News(models.Model):
    """Model for team news and announcements"""

    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    content = models.TextField()
    excerpt = models.TextField(max_length=500, help_text="Short summary for preview")

    featured_image = models.ImageField(upload_to='news/', blank=True, null=True)

    # Related match (optional)
    related_match = models.ForeignKey(Match, on_delete=models.SET_NULL, null=True, blank=True, related_name='news_articles')

    is_published = models.BooleanField(default=True)
    published_date = models.DateTimeField(default=timezone.now)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_date']
        verbose_name_plural = "News"

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    """Model for photo gallery"""

    CATEGORY_CHOICES = [
        ('match', 'Match Photos'),
        ('training', 'Training'),
        ('team', 'Team Events'),
        ('youth', 'Youth Team'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    description = models.TextField(blank=True)

    # Optional link to match
    related_match = models.ForeignKey(Match, on_delete=models.SET_NULL, null=True, blank=True, related_name='photos')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title


class Sponsor(models.Model):
    """Model for team sponsors"""

    TIER_CHOICES = [
        ('platinum', 'Platinum'),
        ('gold', 'Gold'),
        ('silver', 'Silver'),
        ('bronze', 'Bronze'),
    ]

    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='sponsors/')
    website = models.URLField(blank=True)
    tier = models.CharField(max_length=20, choices=TIER_CHOICES, default='bronze')
    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0, help_text="Display order (lower numbers first)")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-tier', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_tier_display()})"


class ContactMessage(models.Model):
    """Model for contact form submissions"""

    INQUIRY_TYPE_CHOICES = [
        ('youth', 'Youth Team Enrollment'),
        ('sponsor', 'Sponsorship Inquiry'),
        ('general', 'General Inquiry'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    inquiry_type = models.CharField(max_length=20, choices=INQUIRY_TYPE_CHOICES)
    subject = models.CharField(max_length=300)
    message = models.TextField()

    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject} ({self.created_at.strftime('%Y-%m-%d')})"
