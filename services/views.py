from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.request import Request
from django.db.models import Count, Exists, OuterRef, QuerySet, Avg, Q
from django.utils import timezone
from datetime import timedelta
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from django.contrib.auth import get_user_model

from .models import ServiceCategory, ServiceItem, ServiceGallery, Like, Comment, Rating, Testimonial, Contact, Swiper, Brands, Tag, ServiceHighlight
from .serializers import (
    ServiceCategorySerializer,
    ServiceItemListSerializer,
    ServiceItemDetailSerializer,
    ServiceGallerySerializer,
    LikeSerializer,
    CommentSerializer,
    RatingSerializer,
    TestimonialSerializer,
    ContactSerializer,
    SwiperSerializer,
    BrandsSerializer,
    TagSerializer,
    ServiceHighlightSerializer,
)
from .filters import ServiceItemFilter
from .analytics_serializers import AdminAnalyticsSerializer
from typing import Any

User = get_user_model()


@extend_schema_view(
    list=extend_schema(description="List all active tags"),
    retrieve=extend_schema(description="Retrieve a specific tag"),
    create=extend_schema(description="Create a new tag (Admin only)"),
    update=extend_schema(description="Update a tag (Admin only)"),
    partial_update=extend_schema(description="Partially update a tag (Admin only)"),
    destroy=extend_schema(description="Delete a tag (Admin only)"),
)
class TagViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Tag.
    - List/Retrieve: AllowAny (only active for public)
    - Create/Update/Delete: Admin only
    """
    serializer_class = TagSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['name']
    filterset_fields = ['is_active']
    
    def get_queryset(self) -> QuerySet[Tag]:
        """Return active tags for non-admin users, all for admins."""
        if self.request.user.is_staff:
            return Tag.objects.all()
        return Tag.objects.filter(is_active=True)
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]


@extend_schema_view(
    list=extend_schema(description="List all service categories"),
    retrieve=extend_schema(description="Retrieve a specific service category"),
    create=extend_schema(description="Create a new service category (Admin only)"),
    update=extend_schema(description="Update a service category (Admin only)"),
    partial_update=extend_schema(description="Partially update a service category (Admin only)"),
    destroy=extend_schema(description="Delete a service category (Admin only)"),
)
class ServiceCategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ServiceCategory.
    - List/Retrieve: AllowAny (only active for public)
    - Create/Update/Delete: Admin only
    """
    serializer_class = ServiceCategorySerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend]
    search_fields = ['name']
    filterset_fields = ['is_active', 'featured']
    
    def get_queryset(self) -> QuerySet[ServiceCategory]:
        """Return active categories for non-admin users, all for admins."""
        if self.request.user.is_staff:
            return ServiceCategory.objects.all()
        return ServiceCategory.objects.filter(is_active=True)
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]


@extend_schema_view(
    list=extend_schema(
        description="List all service items with filtering by category, tags, price range, and search",
        parameters=[
            OpenApiParameter(
                name='category__slug',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter by category slug'
            ),
            OpenApiParameter(
                name='tags',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter by tags (comma-separated tag slugs, e.g., beach,luxury)'
            ),
            OpenApiParameter(
                name='min_price',
                type=OpenApiTypes.NUMBER,
                location=OpenApiParameter.QUERY,
                description='Minimum price filter'
            ),
            OpenApiParameter(
                name='max_price',
                type=OpenApiTypes.NUMBER,
                location=OpenApiParameter.QUERY,
                description='Maximum price filter'
            ),
            OpenApiParameter(
                name='search',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Search by service title'
            ),
        ]
    ),
    retrieve=extend_schema(description="Retrieve a specific service item with gallery and comments"),
    create=extend_schema(description="Create a new service item (Admin only)"),
    update=extend_schema(description="Update a service item (Admin only)"),
    partial_update=extend_schema(description="Partially update a service item (Admin only)"),
    destroy=extend_schema(description="Delete a service item (Admin only)"),
)
class ServiceItemViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ServiceItem.
    - List/Retrieve: AllowAny
    - Create/Update/Delete: Admin only
    - Optimized with select_related and prefetch_related
    - Annotates likes_count and comments_count
    - Includes is_liked field for authenticated users
    - Supports filtering by tags, price range, and search
    """
    
    serializer_class = ServiceItemListSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = ServiceItemFilter
    search_fields = ['title', 'description']
    
    def get_queryset(self) -> QuerySet[ServiceItem]:
        """
        Optimize queryset with annotations and select_related.
        """
        from django.db.models import Avg, Subquery
        
        queryset = ServiceItem.objects.select_related('category').prefetch_related(
            'gallery_images',
            'comments__user',
            'ratings__user'
        ).annotate(
            likes_count=Count('likes', distinct=True),
            comments_count=Count('comments', distinct=True),
            ratings_count=Count('ratings', distinct=True),
            avg_rating=Avg('ratings__rating')
        )
        
        # Add user_has_liked annotation for authenticated users
        if self.request.user.is_authenticated:
            user_like = Like.objects.filter(
                user=self.request.user,
                service_item=OuterRef('pk')
            )
            queryset = queryset.annotate(
                user_has_liked=Exists(user_like)
            )
            
            # Add user's rating annotation
            user_rating_subquery = Rating.objects.filter(
                user=self.request.user,
                service_item=OuterRef('pk')
            ).values('rating')[:1]
            queryset = queryset.annotate(
                user_rating_value=Subquery(user_rating_subquery)
            )
        
        return queryset
    
    def get_serializer_class(self):
        """Use detailed serializer for retrieve action."""
        if self.action == 'retrieve':
            return ServiceItemDetailSerializer
        return ServiceItemListSerializer
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]


@extend_schema_view(
    list=extend_schema(description="List all likes by the current user"),
    create=extend_schema(description="Like a service item (toggle mechanism)"),
    destroy=extend_schema(description="Unlike a service item"),
)
class LikeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Like management.
    - Create: Toggle like/unlike
    - List: User's liked services
    - Destroy: Unlike a service
    - Authentication required for all actions
    """
    serializer_class = LikeSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'delete']
    
    def get_queryset(self) -> QuerySet[Like]:
        """Return only the current user's likes."""
        return Like.objects.filter(user=self.request.user).select_related('service_item', 'user')
    
    def create(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Toggle like/unlike mechanism.
        If like exists, delete it (unlike). Otherwise, create it (like).
        """
        service_item_id = request.data.get('service_item')
        
        if not service_item_id:
            return Response(
                {'error': 'service_item is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Check if like already exists
            like = Like.objects.get(user=request.user, service_item_id=service_item_id)
            like.delete()
            return Response(
                {'message': 'Service unliked successfully', 'liked': False},
                status=status.HTTP_200_OK
            )
        except Like.DoesNotExist:
            # Create new like
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(
                {'message': 'Service liked successfully', 'liked': True, 'data': serializer.data},
                status=status.HTTP_201_CREATED
            )


@extend_schema_view(
    list=extend_schema(
        description="List comments (optionally filter by service_item)",
        parameters=[
            OpenApiParameter(
                name='service_item',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
                description='Filter by service item ID'
            ),
        ]
    ),
    create=extend_schema(description="Create a comment on a service item"),
    destroy=extend_schema(description="Delete a comment (own comment or admin)"),
)
class CommentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Comment management.
    - List: All comments (with optional filtering by service_item)
    - Create: Authenticated users can comment
    - Destroy: Users can delete their own comments, admins can delete any
    """
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['service_item']
    http_method_names = ['get', 'post', 'delete']
    
    def get_queryset(self) -> QuerySet[Comment]:
        """Return comments with user information."""
        return Comment.objects.select_related('user', 'service_item').all()
    
    def perform_destroy(self, instance: Comment) -> None:
        """Allow users to delete their own comments, admins can delete any."""
        if instance.user != self.request.user and not self.request.user.is_staff:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You can only delete your own comments.")
        instance.delete()


@extend_schema_view(
    list=extend_schema(
        description="List ratings (optionally filter by service_item)",
        parameters=[
            OpenApiParameter(
                name='service_item',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
                description='Filter by service item ID'
            ),
        ]
    ),
    create=extend_schema(description="Create or update a rating on a service item"),
    destroy=extend_schema(description="Delete a rating (own rating only)"),
)
class RatingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Rating management.
    - List: All ratings (with optional filtering by service_item)
    - Create: Authenticated users can rate (or update existing rating)
    - Destroy: Users can delete their own ratings
    """
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['service_item']
    http_method_names = ['get', 'post', 'delete']
    
    def get_queryset(self) -> QuerySet[Rating]:
        """Return ratings with user and service information."""
        return Rating.objects.select_related('user', 'service_item').all()
    
    def create(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """
        Create or update rating mechanism.
        If rating exists, update it. Otherwise, create it.
        """
        service_item_id = request.data.get('service_item')
        rating_value = request.data.get('rating')
        
        if not service_item_id:
            return Response(
                {'error': 'service_item is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not rating_value:
            return Response(
                {'error': 'rating is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Check if rating already exists
            rating_obj = Rating.objects.get(user=request.user, service_item_id=service_item_id)
            # Update existing rating
            serializer = self.get_serializer(rating_obj, data=request.data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(
                {'message': 'Rating updated successfully', 'data': serializer.data},
                status=status.HTTP_200_OK
            )
        except Rating.DoesNotExist:
            # Create new rating
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(
                {'message': 'Rating created successfully', 'data': serializer.data},
                status=status.HTTP_201_CREATED
            )
    
    def perform_destroy(self, instance: Rating) -> None:
        """Allow users to delete their own ratings only."""
        if instance.user != self.request.user and not self.request.user.is_staff:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You can only delete your own ratings.")
        instance.delete()


@extend_schema_view(
    list=extend_schema(description="List active testimonials"),
    retrieve=extend_schema(description="Retrieve a specific testimonial"),
    create=extend_schema(description="Create a testimonial (Admin only)"),
    update=extend_schema(description="Update a testimonial (Admin only)"),
    partial_update=extend_schema(description="Partially update a testimonial (Admin only)"),
    destroy=extend_schema(description="Delete a testimonial (Admin only)"),
)
class TestimonialViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Testimonial management.
    - List/Retrieve: Returns only active testimonials for public
    - Create/Update/Delete: Admin only
    """
    serializer_class = TestimonialSerializer
    
    def get_queryset(self) -> QuerySet[Testimonial]:
        """Return active testimonials for non-admin users, all for admins."""
        if self.request.user.is_staff:
            return Testimonial.objects.all()
        return Testimonial.objects.filter(is_active=True)
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]


@extend_schema_view(
    list=extend_schema(description="List contact submissions (Admin only)"),
    retrieve=extend_schema(description="Retrieve a contact submission (Admin only)"),
    create=extend_schema(description="Submit a contact form (Public)"),
    update=extend_schema(description="Update contact status (Admin only)"),
    partial_update=extend_schema(description="Partially update contact status (Admin only)"),
    destroy=extend_schema(description="Delete a contact submission (Admin only)"),
)
class ContactViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Contact form submissions.
    - Create: Public (anyone can submit)
    - List/Retrieve/Update/Delete: Admin only
    """
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    
    def get_permissions(self):
        """AllowAny for create, Admin for everything else."""
        if self.action == 'create':
            return [AllowAny()]
        return [IsAdminUser()]


@extend_schema_view(
    list=extend_schema(description="List active swiper slides"),
    retrieve=extend_schema(description="Retrieve a specific swiper slide"),
    create=extend_schema(description="Create a swiper slide (Admin only)"),
    update=extend_schema(description="Update a swiper slide (Admin only)"),
    partial_update=extend_schema(description="Partially update a swiper slide (Admin only)"),
    destroy=extend_schema(description="Delete a swiper slide (Admin only)"),
)
class SwiperViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Swiper slides.
    - List/Retrieve: Returns only active slides for public
    - Create/Update/Delete: Admin only
    """
    serializer_class = SwiperSerializer
    
    def get_queryset(self) -> QuerySet[Swiper]:
        """Return active slides for non-admin users, all for admins."""
        if self.request.user.is_staff:
            return Swiper.objects.all()
        return Swiper.objects.filter(is_active=True)
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]


@extend_schema_view(
    list=extend_schema(description="List all brands/partners"),
    retrieve=extend_schema(description="Retrieve a specific brand"),
    create=extend_schema(description="Create a brand (Admin only)"),
    update=extend_schema(description="Update a brand (Admin only)"),
    partial_update=extend_schema(description="Partially update a brand (Admin only)"),
    destroy=extend_schema(description="Delete a brand (Admin only)"),
)
class BrandsViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Brands - Partner/sponsor logos.
    - List/Retrieve: Public access
    - Create/Update/Delete: Admin only
    """
    queryset = Brands.objects.all()
    serializer_class = BrandsSerializer
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]


@extend_schema_view(
    list=extend_schema(description="Get comprehensive admin analytics dashboard data"),
)
class AdminAnalyticsViewSet(viewsets.ViewSet):
    """
    ViewSet for Admin analytics dashboard.
    Returns comprehensive analytics including:
    - User statistics
    - Service metrics
    - Engagement data
    - Contact submissions
    - Content statistics
    
    Admin authentication required.
    """
    permission_classes = [IsAdminUser]
    
    def list(self, request: Request) -> Response:
        """
        Get all analytics data in a single response.
        Optimized with aggregation queries to minimize database hits.
        """
        # Calculate timestamp for "30 days ago" and "7 days ago"
        thirty_days_ago = timezone.now() - timedelta(days=30)
        seven_days_ago = timezone.now() - timedelta(days=7)
        
        # ============================================
        # USER ANALYTICS
        # ============================================
        total_users = User.objects.count()
        new_users_last_30_days = User.objects.filter(date_joined__gte=thirty_days_ago).count()
        users_with_profile_picture = User.objects.exclude(profile_picture='').exclude(profile_picture__isnull=True).count()
        
        # Count users with at least one activity (like, comment, or rating)
        users_with_likes = Like.objects.values('user').distinct().count()
        users_with_comments = Comment.objects.values('user').distinct().count()
        users_with_ratings = Rating.objects.values('user').distinct().count()
        # Use a set to avoid double counting users with multiple activity types
        active_user_ids = set(
            list(Like.objects.values_list('user_id', flat=True).distinct()) +
            list(Comment.objects.values_list('user_id', flat=True).distinct()) +
            list(Rating.objects.values_list('user_id', flat=True).distinct())
        )
        active_users = len(active_user_ids)
        
        user_analytics = {
            'total_users': total_users,
            'new_users_last_30_days': new_users_last_30_days,
            'users_with_profile_picture': users_with_profile_picture,
            'active_users': active_users,
        }
        
        # ============================================
        # SERVICE ANALYTICS
        # ============================================
        total_service_items = ServiceItem.objects.count()
        total_categories = ServiceCategory.objects.count()
        active_categories = ServiceCategory.objects.filter(is_active=True).count()
        featured_categories = ServiceCategory.objects.filter(featured=True).count()
        
        # Categories breakdown
        categories_breakdown = ServiceCategory.objects.annotate(
            count=Count('service_items')
        ).values('name', 'slug', 'count').order_by('-count')
        
        categories_breakdown_data = [
            {
                'category_name': cat['name'],
                'category_slug': cat['slug'],
                'count': cat['count']
            }
            for cat in categories_breakdown
        ]
        
        # Most popular services (by likes, comments, and ratings)
        most_popular_services = ServiceItem.objects.annotate(
            likes_count=Count('likes', distinct=True),
            comments_count=Count('comments', distinct=True),
            ratings_count=Count('ratings', distinct=True),
            avg_rating=Avg('ratings__rating')
        ).filter(
            Q(likes_count__gt=0) | Q(comments_count__gt=0) | Q(ratings_count__gt=0)
        ).order_by('-likes_count', '-avg_rating')[:10]
        
        most_popular_services_data = [
            {
                'id': service.id,
                'title': service.title,
                'slug': service.slug,
                'likes_count': service.likes_count,
                'comments_count': service.comments_count,
                'ratings_count': service.ratings_count,
                'average_rating': round(service.avg_rating, 2) if service.avg_rating else 0.0,
            }
            for service in most_popular_services
        ]
        
        service_analytics = {
            'total_service_items': total_service_items,
            'total_categories': total_categories,
            'active_categories': active_categories,
            'featured_categories': featured_categories,
            'categories_breakdown': categories_breakdown_data,
            'most_popular_services': most_popular_services_data,
        }
        
        # ============================================
        # ENGAGEMENT ANALYTICS
        # ============================================
        total_likes = Like.objects.count()
        total_comments = Comment.objects.count()
        total_ratings = Rating.objects.count()
        
        # Calculate average rating across all ratings
        avg_rating_result = Rating.objects.aggregate(Avg('rating'))
        average_rating = round(avg_rating_result['rating__avg'], 2) if avg_rating_result['rating__avg'] else 0.0
        
        # Count services with at least one like/comment/rating
        services_with_likes = ServiceItem.objects.annotate(
            likes_count=Count('likes')
        ).filter(likes_count__gt=0).count()
        
        services_with_comments = ServiceItem.objects.annotate(
            comments_count=Count('comments')
        ).filter(comments_count__gt=0).count()
        
        services_with_ratings = ServiceItem.objects.annotate(
            ratings_count=Count('ratings')
        ).filter(ratings_count__gt=0).count()
        
        engagement_analytics = {
            'total_likes': total_likes,
            'total_comments': total_comments,
            'total_ratings': total_ratings,
            'average_rating': average_rating,
            'services_with_likes': services_with_likes,
            'services_with_comments': services_with_comments,
            'services_with_ratings': services_with_ratings,
        }
        
        # ============================================
        # CONTACT ANALYTICS
        # ============================================
        total_contacts = Contact.objects.count()
        
        # Breakdown by status
        contact_status_counts = Contact.objects.values('status').annotate(count=Count('id'))
        by_status = {
            'new': 0,
            'in_progress': 0,
            'resolved': 0,
            'closed': 0,
        }
        for status_count in contact_status_counts:
            by_status[status_count['status']] = status_count['count']
        
        # Recent contacts (last 10)
        recent_contacts = Contact.objects.order_by('-created_at')[:10]
        recent_contacts_data = [
            {
                'id': contact.id,
                'name': contact.name,
                'email': contact.email,
                'subject': contact.subject,
                'status': contact.status,
                'created_at': contact.created_at,
            }
            for contact in recent_contacts
        ]
        
        # New contacts in last 7 days
        new_contacts_last_7_days = Contact.objects.filter(created_at__gte=seven_days_ago).count()
        
        contact_analytics = {
            'total_contacts': total_contacts,
            'by_status': by_status,
            'recent_contacts': recent_contacts_data,
            'new_contacts_last_7_days': new_contacts_last_7_days,
        }
        
        # ============================================
        # CONTENT ANALYTICS
        # ============================================
        total_testimonials = Testimonial.objects.count()
        active_testimonials = Testimonial.objects.filter(is_active=True).count()
        total_swiper_slides = Swiper.objects.count()
        active_swiper_slides = Swiper.objects.filter(is_active=True).count()
        total_brands = Brands.objects.count()
        total_gallery_images = ServiceGallery.objects.count()
        
        content_analytics = {
            'total_testimonials': total_testimonials,
            'active_testimonials': active_testimonials,
            'total_swiper_slides': total_swiper_slides,
            'active_swiper_slides': active_swiper_slides,
            'total_brands': total_brands,
            'total_gallery_images': total_gallery_images,
        }
        
        # ============================================
        # COMBINE ALL ANALYTICS
        # ============================================
        analytics_data = {
            'user_analytics': user_analytics,
            'service_analytics': service_analytics,
            'engagement_analytics': engagement_analytics,
            'contact_analytics': contact_analytics,
            'content_analytics': content_analytics,
            'generated_at': timezone.now(),
        }
        
        # Serialize and return
        serializer = AdminAnalyticsSerializer(analytics_data)
        return Response(serializer.data, status=status.HTTP_200_OK)


@extend_schema_view(
    list=extend_schema(
        description="List service highlights with optional filtering by service_item",
        parameters=[
            OpenApiParameter(
                name='service_item',
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
                description='Filter highlights by service item ID'
            ),
        ]
    ),
    retrieve=extend_schema(description="Retrieve a specific highlight"),
    create=extend_schema(description="Create a highlight (Admin only)"),
    update=extend_schema(description="Update a highlight (Admin only)"),
    partial_update=extend_schema(description="Partially update a highlight (Admin only)"),
    destroy=extend_schema(description="Delete a highlight (Admin only)"),
)
class ServiceHighlightViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ServiceHighlight management.
    - List/Retrieve: AllowAny
    - Create/Update/Delete: Admin only
    - Supports filtering by service_item ID
    """
    serializer_class = ServiceHighlightSerializer
    permission_classes = [AllowAny]  # Permissions handled in get_permissions
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['service_item']
    
    def get_queryset(self) -> QuerySet[ServiceHighlight]:
        """Return all highlights, can be filtered by service_item."""
        return ServiceHighlight.objects.select_related('service_item').all()
    
    def get_permissions(self):
        """Admin permissions for write operations, AllowAny for reads."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]
        return [AllowAny()]
