from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ServiceCategoryViewSet,
    ServiceItemViewSet,
    LikeViewSet,
    CommentViewSet,
    RatingViewSet,
    TestimonialViewSet,
    ContactViewSet,
    SwiperViewSet,
    BrandsViewSet,
    AdminAnalyticsViewSet,
    TagViewSet,
    ServiceHighlightViewSet,
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'tags', TagViewSet, basename='tag')
router.register(r'categories', ServiceCategoryViewSet, basename='servicecategory')
router.register(r'items', ServiceItemViewSet, basename='serviceitem')
router.register(r'highlights', ServiceHighlightViewSet, basename='servicehighlight')
router.register(r'likes', LikeViewSet, basename='like')
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'ratings', RatingViewSet, basename='rating')
router.register(r'testimonials', TestimonialViewSet, basename='testimonial')
router.register(r'contact', ContactViewSet, basename='contact')
router.register(r'swiper', SwiperViewSet, basename='swiper')
router.register(r'brands', BrandsViewSet, basename='brands')
router.register(r'admin-analytics', AdminAnalyticsViewSet, basename='admin-analytics')

urlpatterns = [
    path('', include(router.urls)),
]
