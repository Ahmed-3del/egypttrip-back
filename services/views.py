from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.request import Request
from django.db.models import Count, Exists, OuterRef, QuerySet
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from .models import ServiceCategory, ServiceItem, ServiceGallery, Like, Comment, Testimonial, Contact, Swiper, Brands
from .serializers import (
    ServiceCategorySerializer,
    ServiceItemListSerializer,
    ServiceItemDetailSerializer,
    ServiceGallerySerializer,
    LikeSerializer,
    CommentSerializer,
    TestimonialSerializer,
    ContactSerializer,
    SwiperSerializer,
    BrandsSerializer,
)
from typing import Any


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
        description="List all service items with filtering by category",
        parameters=[
            OpenApiParameter(
                name='category',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter by category slug'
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
    """
    
    serializer_class = ServiceItemListSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category__slug']
    
    def get_queryset(self) -> QuerySet[ServiceItem]:
        """
        Optimize queryset with annotations and select_related.
        """
        queryset = ServiceItem.objects.select_related('category').prefetch_related(
            'gallery_images',
            'comments__user'
        ).annotate(
            likes_count=Count('likes', distinct=True),
            comments_count=Count('comments', distinct=True)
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


