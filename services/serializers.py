from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import ServiceCategory, ServiceItem, ServiceGallery, Like, Comment, Testimonial, Contact, Swiper, Brands
from typing import Any, Dict

User = get_user_model()


class ServiceCategorySerializer(serializers.ModelSerializer):
    """
    Serializer for ServiceCategory.
    Returns translated 'name' based on Accept-Language header.
    """
    
    class Meta:
        model = ServiceCategory
        fields = [
            'id', 'name', 'subtitle', 'slug', 'description', 'thumbnail',
            'is_active', 'order', 'featured', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ServiceGallerySerializer(serializers.ModelSerializer):
    """
    Serializer for ServiceGallery - multiple images per service.
    """
    
    class Meta:
        model = ServiceGallery
        fields = ['id', 'image', 'order']
        read_only_fields = ['id']


class ServiceItemListSerializer(serializers.ModelSerializer):
    """
    List serializer for ServiceItem.
    Includes is_liked field, likes_count, comments_count, and translatable fields.
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_liked = serializers.SerializerMethodField()
    likes_count = serializers.IntegerField(read_only=True)
    comments_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = ServiceItem
        fields = [
            'id',
            'category',
            'category_name',
            'title',
            'subtitle',
            'slug',
            'description',
            'price',
            'discount_price',
            'per_person',
            'thumbnail',
            'is_liked',
            'likes_count',
            'comments_count',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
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
    Extends list serializer with gallery images and recent comments.
    """
    gallery_images = ServiceGallerySerializer(many=True, read_only=True)
    recent_comments = serializers.SerializerMethodField()
    
    class Meta(ServiceItemListSerializer.Meta):
        fields = ServiceItemListSerializer.Meta.fields + ['gallery_images', 'recent_comments']
    
    def get_recent_comments(self, obj: ServiceItem) -> list:
        """Get the 5 most recent comments for this service."""
        comments = obj.comments.select_related('user').order_by('-created_at')[:5]
        return CommentSerializer(comments, many=True, context=self.context).data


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


class TestimonialSerializer(serializers.ModelSerializer):
    """
    Serializer for Testimonial.
    Returns translated fields based on Accept-Language header.
    """
    
    class Meta:
        model = Testimonial
        fields = [
            'id',
            'name',
            'title',
            'text',
            'rating',
            'image',
            'is_active',
            'order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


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
    Returns translated fields based on Accept-Language header.
    """
    
    class Meta:
        model = Swiper
        fields = [
            'id',
            'title',
            'description',
            'image',
            'link',
            'btn_text',
            'is_active',
            'order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class BrandsSerializer(serializers.ModelSerializer):
    """
    Serializer for Brands - Partner/sponsor brands displayed on homepage.
    """
    
    class Meta:
        model = Brands
        fields = [
            'id',
            'name',
            'image',
            'link',
            'order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']



