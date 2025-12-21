from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import ServiceCategory, ServiceItem, ServiceGallery, Like, Comment, Rating, Testimonial, Contact, Swiper, Brands, Tag, ServiceHighlight
from typing import Any, Dict

User = get_user_model()


class TagSerializer(serializers.ModelSerializer):
    """
    Serializer for Tag.
    - For GET requests: Returns translated fields based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields (name_en, name_de, etc.)
    """
    # Make base fields read-only
    name = serializers.CharField(read_only=True, required=False)
    slug = serializers.CharField(read_only=True, required=False)
    
    # Translation fields for name
    name_en = serializers.CharField(required=False, allow_blank=True)
    name_de = serializers.CharField(required=False, allow_blank=True)
    name_it = serializers.CharField(required=False, allow_blank=True)
    name_ar = serializers.CharField(required=False, allow_blank=True)
    name_cs = serializers.CharField(required=False, allow_blank=True)
    name_nl = serializers.CharField(required=False, allow_blank=True)
    name_pl = serializers.CharField(required=False, allow_blank=True)
    
    # Translation fields for slug
    slug_en = serializers.CharField(required=False, allow_blank=True)
    slug_de = serializers.CharField(required=False, allow_blank=True)
    slug_it = serializers.CharField(required=False, allow_blank=True)
    slug_ar = serializers.CharField(required=False, allow_blank=True)
    slug_cs = serializers.CharField(required=False, allow_blank=True)
    slug_nl = serializers.CharField(required=False, allow_blank=True)
    slug_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Tag
        fields = [
            'id', 'name', 'slug',
            'name_en', 'name_de', 'name_it', 'name_ar', 'name_cs', 'name_nl', 'name_pl',
            'slug_en', 'slug_de', 'slug_it', 'slug_ar', 'slug_cs', 'slug_nl', 'slug_pl',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'name', 'slug', 'created_at', 'updated_at']
        # Slug fields are optional - they're auto-generated from name if not provided
        extra_kwargs = {
            'slug_en': {'required': False, 'allow_blank': True},
            'slug_de': {'required': False, 'allow_blank': True},
            'slug_it': {'required': False, 'allow_blank': True},
            'slug_ar': {'required': False, 'allow_blank': True},
            'slug_cs': {'required': False, 'allow_blank': True},
            'slug_nl': {'required': False, 'allow_blank': True},
            'slug_pl': {'required': False, 'allow_blank': True},
        }


class ServiceCategorySerializer(serializers.ModelSerializer):
    """
    Serializer for ServiceCategory.
    - For GET requests: Returns translated fields based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields (name_en, subtitle_en, etc.)
    - Requires name_en for new categories to ensure slug generation
    """
    # Make base fields read-only
    name = serializers.CharField(read_only=True, required=False)
    subtitle = serializers.CharField(read_only=True, required=False)
    description = serializers.CharField(read_only=True, required=False)
    slug = serializers.CharField(read_only=True, required=False)
    
    # Translation fields
    name_en = serializers.CharField(required=False, allow_blank=True)
    name_de = serializers.CharField(required=False, allow_blank=True)
    name_it = serializers.CharField(required=False, allow_blank=True)
    name_ar = serializers.CharField(required=False, allow_blank=True)
    name_cs = serializers.CharField(required=False, allow_blank=True)
    name_nl = serializers.CharField(required=False, allow_blank=True)
    name_pl = serializers.CharField(required=False, allow_blank=True)
    
    subtitle_en = serializers.CharField(required=False, allow_blank=True)
    subtitle_de = serializers.CharField(required=False, allow_blank=True)
    subtitle_it = serializers.CharField(required=False, allow_blank=True)
    subtitle_ar = serializers.CharField(required=False, allow_blank=True)
    subtitle_cs = serializers.CharField(required=False, allow_blank=True)
    subtitle_nl = serializers.CharField(required=False, allow_blank=True)
    subtitle_pl = serializers.CharField(required=False, allow_blank=True)
    
    description_en = serializers.CharField(required=False, allow_blank=True)
    description_de = serializers.CharField(required=False, allow_blank=True)
    description_it = serializers.CharField(required=False, allow_blank=True)
    description_ar = serializers.CharField(required=False, allow_blank=True)
    description_cs = serializers.CharField(required=False, allow_blank=True)
    description_nl = serializers.CharField(required=False, allow_blank=True)
    description_pl = serializers.CharField(required=False, allow_blank=True)
    
    slug_en = serializers.CharField(required=False, allow_blank=True)
    slug_de = serializers.CharField(required=False, allow_blank=True)
    slug_it = serializers.CharField(required=False, allow_blank=True)
    slug_ar = serializers.CharField(required=False, allow_blank=True)
    slug_cs = serializers.CharField(required=False, allow_blank=True)
    slug_nl = serializers.CharField(required=False, allow_blank=True)
    slug_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = ServiceCategory
        fields = [
            'id', 'name', 'subtitle', 'slug', 'description',
            'name_en', 'name_de', 'name_it', 'name_ar', 'name_cs', 'name_nl', 'name_pl',
            'subtitle_en', 'subtitle_de', 'subtitle_it', 'subtitle_ar', 'subtitle_cs', 'subtitle_nl', 'subtitle_pl',
            'description_en', 'description_de', 'description_it', 'description_ar', 'description_cs', 'description_nl', 'description_pl',
            'slug_en', 'slug_de', 'slug_it', 'slug_ar', 'slug_cs', 'slug_nl', 'slug_pl',
            'thumbnail', 'is_active', 'order', 'featured', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'name', 'subtitle', 'slug', 'description', 'created_at', 'updated_at']
        # Slug fields are optional - they're auto-generated from name if not provided
        extra_kwargs = {
            'slug_en': {'required': False, 'allow_blank': True},
            'slug_de': {'required': False, 'allow_blank': True},
            'slug_it': {'required': False, 'allow_blank': True},
            'slug_ar': {'required': False, 'allow_blank': True},
            'slug_cs': {'required': False, 'allow_blank': True},
            'slug_nl': {'required': False, 'allow_blank': True},
            'slug_pl': {'required': False, 'allow_blank': True},
        }
    
    def validate(self, data):
        """Ensure English name is provided for new categories."""
        # Only validate for new instances (create) or if name_en is being explicitly set to empty
        if not self.instance:  # Creating new category
            if not data.get('name_en'):
                raise serializers.ValidationError({
                    'name_en': 'English name is required for new categories.'
                })
        return data


class ServiceGallerySerializer(serializers.ModelSerializer):
    """
    Serializer for ServiceGallery - multiple images per service.
    """
    
    class Meta:
        model = ServiceGallery
        fields = ['id', 'image', 'order']
        read_only_fields = ['id']


class ServiceHighlightSerializer(serializers.ModelSerializer):
    """
    Serializer for ServiceHighlight - key features/highlights.
    - For GET requests: Returns translated text based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields (text_en, text_de, etc.)
    """
    # Make base field read-only
    text = serializers.CharField(read_only=True, required=False)
    
    # Translation fields for text
    text_en = serializers.CharField(required=False, allow_blank=True)
    text_de = serializers.CharField(required=False, allow_blank=True)
    text_it = serializers.CharField(required=False, allow_blank=True)
    text_ar = serializers.CharField(required=False, allow_blank=True)
    text_cs = serializers.CharField(required=False, allow_blank=True)
    text_nl = serializers.CharField(required=False, allow_blank=True)
    text_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = ServiceHighlight
        fields = [
            'id', 'text',
            'text_en', 'text_de', 'text_it', 'text_ar', 'text_cs', 'text_nl', 'text_pl',
            'icon', 'order'
        ]
        read_only_fields = ['id', 'text']


class ServiceItemListSerializer(serializers.ModelSerializer):
    """
    List serializer for ServiceItem.
    Includes is_liked field, likes_count, comments_count, rating fields, and translatable fields.
    - For GET requests: Returns translated fields based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    tags = TagSerializer(many=True, read_only=True)  # For GET - returns full tag objects
    tag_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        write_only=True,
        required=False,
        source='tags'
    )  # For POST/PATCH - accepts list of tag IDs
    is_liked = serializers.SerializerMethodField()
    likes_count = serializers.IntegerField(read_only=True)
    comments_count = serializers.IntegerField(read_only=True)
    average_rating = serializers.SerializerMethodField()
    ratings_count = serializers.IntegerField(read_only=True)
    user_rating = serializers.SerializerMethodField()
    
    # Make base translatable fields read-only
    title = serializers.CharField(read_only=True, required=False)
    subtitle = serializers.CharField(read_only=True, required=False)
    description = serializers.CharField(read_only=True, required=False)
    slug = serializers.CharField(read_only=True, required=False)
    
    # Translation fields for title
    title_en = serializers.CharField(required=False, allow_blank=True)
    title_de = serializers.CharField(required=False, allow_blank=True)
    title_it = serializers.CharField(required=False, allow_blank=True)
    title_ar = serializers.CharField(required=False, allow_blank=True)
    title_cs = serializers.CharField(required=False, allow_blank=True)
    title_nl = serializers.CharField(required=False, allow_blank=True)
    title_pl = serializers.CharField(required=False, allow_blank=True)
    
    # Translation fields for subtitle
    subtitle_en = serializers.CharField(required=False, allow_blank=True)
    subtitle_de = serializers.CharField(required=False, allow_blank=True)
    subtitle_it = serializers.CharField(required=False, allow_blank=True)
    subtitle_ar = serializers.CharField(required=False, allow_blank=True)
    subtitle_cs = serializers.CharField(required=False, allow_blank=True)
    subtitle_nl = serializers.CharField(required=False, allow_blank=True)
    subtitle_pl = serializers.CharField(required=False, allow_blank=True)
    
    # Translation fields for description
    description_en = serializers.CharField(required=False, allow_blank=True)
    description_de = serializers.CharField(required=False, allow_blank=True)
    description_it = serializers.CharField(required=False, allow_blank=True)
    description_ar = serializers.CharField(required=False, allow_blank=True)
    description_cs = serializers.CharField(required=False, allow_blank=True)
    description_nl = serializers.CharField(required=False,allow_blank=True)
    description_pl = serializers.CharField(required=False, allow_blank=True)
    
    slug_en = serializers.CharField(required=False, allow_blank=True)
    slug_de = serializers.CharField(required=False, allow_blank=True)
    slug_it = serializers.CharField(required=False, allow_blank=True)
    slug_ar = serializers.CharField(required=False, allow_blank=True)
    slug_cs = serializers.CharField(required=False, allow_blank=True)
    slug_nl = serializers.CharField(required=False, allow_blank=True)
    slug_pl = serializers.CharField(required=False, allow_blank=True)
    
    # Make base location field read-only
    location = serializers.CharField(read_only=True, required=False)
    
    # Translation fields for location
    location_en = serializers.CharField(required=False, allow_blank=True)
    location_de = serializers.CharField(required=False, allow_blank=True)
    location_it = serializers.CharField(required=False, allow_blank=True)
    location_ar = serializers.CharField(required=False, allow_blank=True)
    location_cs = serializers.CharField(required=False, allow_blank=True)
    location_nl = serializers.CharField(required=False, allow_blank=True)
    location_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = ServiceItem
        fields = [
            'id',
            'category',
            'category_name',
            'tags',
            'tag_ids',  # Write-only field for updating tags
            'title', 'subtitle', 'slug', 'description',
            'title_en', 'title_de', 'title_it', 'title_ar', 'title_cs', 'title_nl', 'title_pl',
            'subtitle_en', 'subtitle_de', 'subtitle_it', 'subtitle_ar', 'subtitle_cs', 'subtitle_nl', 'subtitle_pl',
            'description_en', 'description_de', 'description_it', 'description_ar', 'description_cs', 'description_nl', 'description_pl',
            'slug_en', 'slug_de', 'slug_it', 'slug_ar', 'slug_cs', 'slug_nl', 'slug_pl',
            'location', 'google_maps_link',
            'location_en', 'location_de', 'location_it', 'location_ar', 'location_cs', 'location_nl', 'location_pl',
            'price',
            'discount_price',
            'per_person',
            'thumbnail',
            'is_liked',
            'likes_count',
            'comments_count',
            'average_rating',
            'ratings_count',
            'user_rating',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'title', 'subtitle', 'slug', 'description', 'location', 'created_at', 'updated_at']
    
    def get_is_liked(self, obj: ServiceItem) -> bool:
        """
        Check if the current user has liked this service item.
        Returns False for anonymous users.
        """
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            # Use annotated field if available (for optimization)
            if hasattr(obj, 'user_has_liked'):
                return obj.user_has_liked
            # Fallback to database query
            return Like.objects.filter(user=request.user, service_item=obj).exists()
        return False
    
    def get_average_rating(self, obj: ServiceItem) -> float:
        """Get the average rating for this service."""
        # Use annotated field if available (for optimization)
        if hasattr(obj, 'avg_rating'):
            return round(obj.avg_rating, 2) if obj.avg_rating else 0.0
        # Fallback to property
        return obj.average_rating
    
    def get_user_rating(self, obj: ServiceItem) -> int | None:
        """Get the current user's rating for this service, if any."""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            # Use annotated field if available (for optimization)
            if hasattr(obj, 'user_rating_value'):
                return obj.user_rating_value
            # Fallback to database query
            try:
                rating = Rating.objects.get(user=request.user, service_item=obj)
                return rating.rating
            except Rating.DoesNotExist:
                return None
        return None


class CommentSerializer(serializers.ModelSerializer):
    """
    Serializer for Comment with user information.
    """
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_name = serializers.CharField(source='user.name', read_only=True)
    
    class Meta:
        model = Comment
        fields = ['id', 'user', 'user_email', 'user_name', 'service_item', 'text', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']
    
    def validate_text(self, value: str) -> str:
        """Validate comment text is not empty after stripping whitespace."""
        if not value.strip():
            raise serializers.ValidationError("Comment text cannot be empty.")
        return value
    
    def create(self, validated_data: Dict[str, Any]) -> Comment:
        """Override create to automatically set user from request."""
        request = self.context.get('request')
        validated_data['user'] = request.user
        return super().create(validated_data)


class ServiceItemDetailSerializer(ServiceItemListSerializer):
    """
    Detail serializer for ServiceItem.
    Extends list serializer with gallery images, recent comments, recent ratings, related items, and highlights.
    """
    gallery_images = ServiceGallerySerializer(many=True, read_only=True)
    highlights = ServiceHighlightSerializer(many=True, read_only=True)
    recent_comments = serializers.SerializerMethodField()
    recent_ratings = serializers.SerializerMethodField()
    related_items = serializers.SerializerMethodField()
    
    class Meta(ServiceItemListSerializer.Meta):
        fields = ServiceItemListSerializer.Meta.fields + ['gallery_images', 'highlights', 'recent_comments', 'recent_ratings', 'related_items']
    
    def get_recent_comments(self, obj: ServiceItem) -> list:
        """Get the 5 most recent comments for this service."""
        comments = obj.comments.select_related('user').order_by('-created_at')[:5]
        return CommentSerializer(comments, many=True, context=self.context).data
    
    def get_recent_ratings(self, obj: ServiceItem) -> list:
        """Get the 5 most recent ratings for this service."""
        ratings = obj.ratings.select_related('user').order_by('-created_at')[:5]
        return RatingSerializer(ratings, many=True, context=self.context).data
    
    def get_related_items(self, obj: ServiceItem) -> list:
        """
        Get related service items based on:
        1. Items with shared tags (prioritized)
        2. Items in the same category
        Returns up to 6 related items, excluding the current item.
        """
        from django.db.models import Count, Q
        
        # Start with items in the same category, excluding current item
        related = ServiceItem.objects.filter(
            category=obj.category
        ).exclude(
            id=obj.id
        )
        
        # If the item has tags, prioritize items with shared tags
        if obj.tags.exists():
            # Annotate with count of shared tags and order by it
            related = related.annotate(
                shared_tags_count=Count(
                    'tags',
                    filter=Q(tags__in=obj.tags.all())
                )
            ).filter(
                shared_tags_count__gt=0
            ).order_by('-shared_tags_count', '-created_at')
        else:
            # If no tags, just order by most recent
            related = related.order_by('-created_at')
        
        # Get up to 6 related items with optimizations
        related_items = related.select_related('category').prefetch_related('tags')[:6]
        
        # Use a lightweight serializer (list serializer without heavy computations)
        # We'll create a simplified version to avoid recursive nesting
        return [{
            'id': item.id,
            'title': item.title,
            'slug': item.slug,
            'category_name': item.category.name,
            'price': str(item.price),
            'discount_price': str(item.discount_price) if item.discount_price else None,
            'thumbnail': self.context['request'].build_absolute_uri(item.thumbnail.url) if item.thumbnail else None,
            'average_rating': item.average_rating,
            'tags': [{'id': tag.id, 'name': tag.name, 'slug': tag.slug} for tag in item.tags.all()],
        } for item in related_items]


class LikeSerializer(serializers.ModelSerializer):
    """
    Serializer for Like - handles like/unlike toggle.
    """
    user_email = serializers.EmailField(source='user.email', read_only=True)
    service_title = serializers.CharField(source='service_item.title', read_only=True)
    
    class Meta:
        model = Like
        fields = ['id', 'user', 'user_email', 'service_item', 'service_title', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']
    
    def create(self, validated_data: Dict[str, Any]) -> Like:
        """Override create to automatically set user from request."""
        request = self.context.get('request')
        validated_data['user'] = request.user
        return super().create(validated_data)


class RatingSerializer(serializers.ModelSerializer):
    """
    Serializer for Rating - handles 1-5 star ratings.
    """
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_name = serializers.CharField(source='user.name', read_only=True)
    service_title = serializers.CharField(source='service_item.title', read_only=True)
    
    class Meta:
        model = Rating
        fields = ['id', 'user', 'user_email', 'user_name', 'service_item', 'service_title', 'rating', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']
    
    def validate_rating(self, value: int) -> int:
        """Validate rating is between 1 and 5."""
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5 stars.")
        return value
    
    def create(self, validated_data: Dict[str, Any]) -> Rating:
        """Override create to automatically set user from request."""
        request = self.context.get('request')
        validated_data['user'] = request.user
        return super().create(validated_data)


class TestimonialSerializer(serializers.ModelSerializer):
    """
    Serializer for Testimonial.
    - For GET requests: Returns translated fields based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields (name_en, title_en, etc.)
    """
    # Make base fields read-only since we use language-specific fields for writing
    name = serializers.CharField(read_only=True, required=False)
    title = serializers.CharField(read_only=True, required=False)
    text = serializers.CharField(read_only=True, required=False)
    
    # Explicitly define all translation fields as writable and optional
    # Name fields
    name_en = serializers.CharField(required=False, allow_blank=True)
    name_de = serializers.CharField(required=False, allow_blank=True)
    name_it = serializers.CharField(required=False, allow_blank=True)
    name_ar = serializers.CharField(required=False, allow_blank=True)
    name_cs = serializers.CharField(required=False, allow_blank=True)
    name_nl = serializers.CharField(required=False, allow_blank=True)
    name_pl = serializers.CharField(required=False, allow_blank=True)
    
    # Title fields
    title_en = serializers.CharField(required=False, allow_blank=True)
    title_de = serializers.CharField(required=False, allow_blank=True)
    title_it = serializers.CharField(required=False, allow_blank=True)
    title_ar = serializers.CharField(required=False, allow_blank=True)
    title_cs = serializers.CharField(required=False, allow_blank=True)
    title_nl = serializers.CharField(required=False, allow_blank=True)
    title_pl = serializers.CharField(required=False, allow_blank=True)
    
    # Text fields
    text_en = serializers.CharField(required=False, allow_blank=True)
    text_de = serializers.CharField(required=False, allow_blank=True)
    text_it = serializers.CharField(required=False, allow_blank=True)
    text_ar = serializers.CharField(required=False, allow_blank=True)
    text_cs = serializers.CharField(required=False, allow_blank=True)
    text_nl = serializers.CharField(required=False, allow_blank=True)
    text_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Testimonial
        fields = [
            'id',
            'name', 'title', 'text',  # Read-only, auto-populated
            'name_en', 'name_de', 'name_it', 'name_ar', 'name_cs', 'name_nl', 'name_pl',
            'title_en', 'title_de', 'title_it', 'title_ar', 'title_cs', 'title_nl', 'title_pl',
            'text_en', 'text_de', 'text_it', 'text_ar', 'text_cs', 'text_nl', 'text_pl',
            'rating',
            'image',
            'is_active',
            'order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'name', 'title', 'text', 'created_at', 'updated_at']


class ContactSerializer(serializers.ModelSerializer):
    """
    Serializer for Contact submissions.
    """
    
    class Meta:
        model = Contact
        fields = [
            'id',
            'name',
            'email',
            'phone',
            'subject',
            'message',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at']
    
    def validate_message(self, value: str) -> str:
        """Validate message is not empty after stripping whitespace."""
        if not value.strip():
            raise serializers.ValidationError("Message cannot be empty.")
        return value


class SwiperSerializer(serializers.ModelSerializer):
    """
    Serializer for Swiper slides.
    - For GET requests: Returns translated fields based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields (title_en, title_de, etc.)
    """
    # Make base fields read-only since we use language-specific fields for writing
    title = serializers.CharField(read_only=True, required=False)
    description = serializers.CharField(read_only=True, required=False)
    btn_text = serializers.CharField(read_only=True, required=False)
    
    # Explicitly define all translation fields as writable and optional
    # English (required for at least one language)
    title_en = serializers.CharField(required=False, allow_blank=True)
    description_en = serializers.CharField(required=False, allow_blank=True)
    btn_text_en = serializers.CharField(required=False, allow_blank=True)
    
    # Other languages (all optional)
    title_de = serializers.CharField(required=False, allow_blank=True)
    description_de = serializers.CharField(required=False, allow_blank=True)
    btn_text_de = serializers.CharField(required=False, allow_blank=True)
    
    title_it = serializers.CharField(required=False, allow_blank=True)
    description_it = serializers.CharField(required=False, allow_blank=True)
    btn_text_it = serializers.CharField(required=False, allow_blank=True)
    
    title_ar = serializers.CharField(required=False, allow_blank=True)
    description_ar = serializers.CharField(required=False, allow_blank=True)
    btn_text_ar = serializers.CharField(required=False, allow_blank=True)
    
    title_cs = serializers.CharField(required=False, allow_blank=True)
    description_cs = serializers.CharField(required=False, allow_blank=True)
    btn_text_cs = serializers.CharField(required=False, allow_blank=True)
    
    title_nl = serializers.CharField(required=False, allow_blank=True)
    description_nl = serializers.CharField(required=False, allow_blank=True)
    btn_text_nl = serializers.CharField(required=False, allow_blank=True)
    
    title_pl = serializers.CharField(required=False, allow_blank=True)
    description_pl = serializers.CharField(required=False, allow_blank=True)
    btn_text_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Swiper
        fields = [
            'id',
            'title', 'description', 'btn_text',  # Read-only, auto-populated
            'title_en', 'description_en', 'btn_text_en',
            'title_de', 'description_de', 'btn_text_de',
            'title_it', 'description_it', 'btn_text_it',
            'title_ar', 'description_ar', 'btn_text_ar',
            'title_cs', 'description_cs', 'btn_text_cs',
            'title_nl', 'description_nl', 'btn_text_nl',
            'title_pl', 'description_pl', 'btn_text_pl',
            'image',
            'link',
            'is_active',
            'order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'title', 'description', 'btn_text', 'created_at', 'updated_at']
    
    def validate(self, data):
        """Ensure at least English title is provided for new instances."""
        if not self.instance and not data.get('title_en'):
            raise serializers.ValidationError({
                'title_en': 'English title is required for new slides.'
            })
        return data


class BrandsSerializer(serializers.ModelSerializer):
    """
    Serializer for Brands - Partner/sponsor brands displayed on homepage.
    - For GET requests: Returns translated 'name' based on Accept-Language header
    - For POST/PUT/PATCH: Accepts language-specific fields (name_en, name_de, etc.)
    """
    # Make base name field read-only since we use language-specific fields for writing
    name = serializers.CharField(read_only=True, required=False)
    
    # Explicitly define all translation fields as writable and optional
    name_en = serializers.CharField(required=False, allow_blank=True)
    name_de = serializers.CharField(required=False, allow_blank=True)
    name_it = serializers.CharField(required=False, allow_blank=True)
    name_ar = serializers.CharField(required=False, allow_blank=True)
    name_cs = serializers.CharField(required=False, allow_blank=True)
    name_nl = serializers.CharField(required=False, allow_blank=True)
    name_pl = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = Brands
        fields = [
            'id',
            'name',  # Read-only, auto-populated based on language
            'name_en', 'name_de', 'name_it', 'name_ar', 'name_cs', 'name_nl', 'name_pl',
            'image',
            'link',
            'order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'name', 'created_at', 'updated_at']



