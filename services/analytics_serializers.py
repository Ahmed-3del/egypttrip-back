from rest_framework import serializers
from typing import Dict, Any, List


class CategoryBreakdownSerializer(serializers.Serializer):
    """Serializer for category breakdown data."""
    category_name = serializers.CharField()
    category_slug = serializers.CharField()
    count = serializers.IntegerField()


class PopularServiceSerializer(serializers.Serializer):
    """Serializer for popular service data."""
    id = serializers.IntegerField()
    title = serializers.CharField()
    slug = serializers.CharField()
    likes_count = serializers.IntegerField()
    comments_count = serializers.IntegerField()
    ratings_count = serializers.IntegerField()
    average_rating = serializers.FloatField()


class UserAnalyticsSerializer(serializers.Serializer):
    """Serializer for user analytics data."""
    total_users = serializers.IntegerField()
    new_users_last_30_days = serializers.IntegerField()
    users_with_profile_picture = serializers.IntegerField()
    active_users = serializers.IntegerField()  # users with at least one activity (like/comment/rating)


class ServiceAnalyticsSerializer(serializers.Serializer):
    """Serializer for service analytics data."""
    total_service_items = serializers.IntegerField()
    total_categories = serializers.IntegerField()
    active_categories = serializers.IntegerField()
    featured_categories = serializers.IntegerField()
    categories_breakdown = CategoryBreakdownSerializer(many=True)
    most_popular_services = PopularServiceSerializer(many=True)


class EngagementAnalyticsSerializer(serializers.Serializer):
    """Serializer for engagement analytics data."""
    total_likes = serializers.IntegerField()
    total_comments = serializers.IntegerField()
    total_ratings = serializers.IntegerField()
    average_rating = serializers.FloatField()
    services_with_likes = serializers.IntegerField()
    services_with_comments = serializers.IntegerField()
    services_with_ratings = serializers.IntegerField()


class ContactStatusBreakdownSerializer(serializers.Serializer):
    """Serializer for contact status breakdown."""
    new = serializers.IntegerField()
    in_progress = serializers.IntegerField()
    resolved = serializers.IntegerField()
    closed = serializers.IntegerField()


class RecentContactSerializer(serializers.Serializer):
    """Serializer for recent contact submissions."""
    id = serializers.IntegerField()
    name = serializers.CharField()
    email = serializers.EmailField()
    subject = serializers.CharField()
    status = serializers.CharField()
    created_at = serializers.DateTimeField()


class ContactAnalyticsSerializer(serializers.Serializer):
    """Serializer for contact submission analytics."""
    total_contacts = serializers.IntegerField()
    by_status = ContactStatusBreakdownSerializer()
    recent_contacts = RecentContactSerializer(many=True)
    new_contacts_last_7_days = serializers.IntegerField()


class ContentAnalyticsSerializer(serializers.Serializer):
    """Serializer for content analytics (testimonials, swipers, brands)."""
    total_testimonials = serializers.IntegerField()
    active_testimonials = serializers.IntegerField()
    total_swiper_slides = serializers.IntegerField()
    active_swiper_slides = serializers.IntegerField()
    total_brands = serializers.IntegerField()
    total_gallery_images = serializers.IntegerField()


class AdminAnalyticsSerializer(serializers.Serializer):
    """Master serializer combining all analytics data."""
    user_analytics = UserAnalyticsSerializer()
    service_analytics = ServiceAnalyticsSerializer()
    engagement_analytics = EngagementAnalyticsSerializer()
    contact_analytics = ContactAnalyticsSerializer()
    content_analytics = ContentAnalyticsSerializer()
    generated_at = serializers.DateTimeField()
