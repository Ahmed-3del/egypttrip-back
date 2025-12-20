from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import ServiceCategory, ServiceItem, ServiceGallery, Like, Comment, Rating, Testimonial, Contact, Swiper, Brands, Tag, ServiceHighlight


class ServiceGalleryInline(admin.TabularInline):
    """Inline admin for ServiceGallery images."""
    model = ServiceGallery
    extra = 1
    fields = ['image', 'order']


class ServiceHighlightInline(admin.TabularInline):
    """Inline admin for ServiceHighlight features."""
    model = ServiceHighlight
    extra = 1
    fields = ['text', 'icon', 'order']


@admin.register(Tag)
class TagAdmin(TranslationAdmin):
    """Admin interface for Tag with translation support."""
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active']
    
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(TranslationAdmin):
    """Admin interface for ServiceCategory with translation support."""
    list_display = ['name', 'slug', 'is_active', 'featured', 'order', 'created_at']
    list_filter = ['is_active', 'featured', 'created_at']
    search_fields = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active', 'featured', 'order']
    
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(ServiceItem)
class ServiceItemAdmin(TranslationAdmin):
    """Admin interface for ServiceItem with translation support and gallery inline."""
    list_display = ['title', 'category', 'price', 'discount_price', 'per_person', 'created_at']
    list_filter = ['category', 'tags', 'per_person', 'created_at']
    search_fields = ['title', 'description', 'slug']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ServiceGalleryInline, ServiceHighlightInline]
    list_editable = ['per_person']
    filter_horizontal = ['tags']
    
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(ServiceGallery)
class ServiceGalleryAdmin(admin.ModelAdmin):
    """Admin interface for ServiceGallery."""
    list_display = ['service_item', 'order', 'created_at']
    list_filter = ['service_item', 'created_at']
    search_fields = ['service_item__title']


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    """Admin interface for Like (read-only)."""
    list_display = ['user', 'service_item', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__email', 'service_item__title']
    readonly_fields = ['user', 'service_item', 'created_at']
    
    def has_add_permission(self, request):
        """Disable add permission - likes should be created via API."""
        return False


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin interface for Comment with moderation capabilities."""
    list_display = ['user', 'service_item', 'text_preview', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__email', 'service_item__title', 'text']
    readonly_fields = ['created_at', 'updated_at']
    
    def text_preview(self, obj):
        """Show preview of comment text."""
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    text_preview.short_description = 'Comment Preview'


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    """Admin interface for Rating (read-only)."""
    list_display = ['user', 'service_item', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['user__email', 'service_item__title']
    readonly_fields = ['user', 'service_item', 'rating', 'created_at', 'updated_at']
    
    def has_add_permission(self, request):
        """Disable add permission - ratings should be created via API."""
        return False


@admin.register(Testimonial)
class TestimonialAdmin(TranslationAdmin):
    """Admin interface for Testimonial with translation support."""
    list_display = ['name', 'title', 'rating', 'is_active', 'order', 'created_at']
    list_filter = ['is_active', 'rating', 'created_at']
    search_fields = ['name', 'title', 'text']
    list_editable = ['is_active', 'order']
    
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    """Admin interface for Contact submissions."""
    list_display = ['name', 'email', 'subject', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    list_editable = ['status']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('status', 'created_at', 'updated_at')
        }),
    )


@admin.register(Swiper)
class SwiperAdmin(TranslationAdmin):
    """Admin interface for Swiper slides with translation support."""
    list_display = ['title', 'is_active', 'order', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['is_active', 'order']
    
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Brands)
class BrandsAdmin(admin.ModelAdmin):
    """Admin interface for Brands/partners."""
    list_display = ['name', 'order', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name']
    list_editable = ['order']


