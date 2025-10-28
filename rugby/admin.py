"""
Django Admin configuration for გარდასახვა Rugby Team
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import Match, Player, News, GalleryImage, Sponsor, ContactMessage


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['opponent', 'team', 'date', 'location', 'status', 'score_display', 'is_home_match']
    list_filter = ['status', 'team', 'is_home_match', 'date']
    search_fields = ['opponent', 'location', 'competition']
    date_hierarchy = 'date'
    ordering = ['-date']

    fieldsets = (
        ('Basic Information', {
            'fields': ('team', 'opponent', 'date', 'location', 'is_home_match', 'competition')
        }),
        ('Match Status', {
            'fields': ('status',)
        }),
        ('Scores', {
            'fields': ('home_score', 'away_score'),
            'description': 'Fill in scores only for completed matches'
        }),
        ('Additional Info', {
            'fields': ('match_report',),
            'classes': ('collapse',)
        }),
    )

    def score_display(self, obj):
        if obj.status == 'completed':
            return obj.final_score
        return '-'
    score_display.short_description = 'Score'


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['jersey_number', 'full_name', 'position', 'team', 'photo_preview', 'matches_played', 'total_points', 'is_active']
    list_filter = ['team', 'position', 'is_active']
    search_fields = ['first_name', 'last_name', 'jersey_number']
    ordering = ['team', 'jersey_number']

    fieldsets = (
        ('Basic Information', {
            'fields': ('first_name', 'last_name', 'jersey_number', 'position', 'team', 'is_active')
        }),
        ('Profile', {
            'fields': ('photo', 'date_of_birth', 'height', 'weight', 'bio', 'joined_date')
        }),
        ('Statistics', {
            'fields': ('matches_played', 'tries', 'conversions', 'penalties'),
            'description': 'Player performance statistics'
        }),
    )

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />', obj.photo.url)
        return '-'
    photo_preview.short_description = 'Photo'


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_date', 'is_published', 'related_match']
    list_filter = ['is_published', 'published_date']
    search_fields = ['title', 'content', 'excerpt']
    date_hierarchy = 'published_date'
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-published_date']

    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'excerpt', 'content', 'featured_image')
        }),
        ('Publishing', {
            'fields': ('is_published', 'published_date', 'related_match')
        }),
    )


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'image_preview', 'category', 'related_match', 'uploaded_at']
    list_filter = ['category', 'uploaded_at']
    search_fields = ['title', 'description']
    date_hierarchy = 'uploaded_at'
    ordering = ['-uploaded_at']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" height="60" style="object-fit: cover; border-radius: 5px;" />', obj.image.url)
        return '-'
    image_preview.short_description = 'Preview'


@admin.register(Sponsor)
class SponsorAdmin(admin.ModelAdmin):
    list_display = ['name', 'logo_preview', 'tier', 'is_active', 'order', 'website']
    list_filter = ['tier', 'is_active']
    search_fields = ['name', 'description']
    ordering = ['order', '-tier', 'name']

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" width="80" height="40" style="object-fit: contain;" />', obj.logo.url)
        return '-'
    logo_preview.short_description = 'Logo'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'inquiry_type', 'subject', 'is_read', 'created_at']
    list_filter = ['inquiry_type', 'is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
    readonly_fields = ['name', 'email', 'phone', 'inquiry_type', 'subject', 'message', 'created_at']

    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone', 'created_at')
        }),
        ('Message', {
            'fields': ('inquiry_type', 'subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read',)
        }),
    )

    def has_add_permission(self, request):
        """Disable adding contact messages through admin"""
        return False
