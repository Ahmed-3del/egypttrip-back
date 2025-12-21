from django.db import models
from django.db.models import Max
from django.conf import settings
from django.utils.text import slugify
from django.utils import timezone
from decimal import Decimal
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from django.db.models.manager import RelatedManager


class Tag(models.Model):
    """
    Tag model - Tags for categorizing service items (e.g., Beach, Adventure, Luxury).
    name field is translatable via django-modeltranslation.
    """
    name = models.CharField(max_length=100, help_text="Tag name (translatable)")
    slug = models.SlugField(max_length=100, unique=True, help_text="URL-safe identifier")
    is_active = models.BooleanField(
        default=True,
        help_text="Display this tag"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Type hints for reverse relations
    if TYPE_CHECKING:
        service_items: RelatedManager['ServiceItem']
    
    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tags"
        ordering = ['name']
    
    def __str__(self) -> str:
        return self.name
    
    def save(self, *args, **kwargs) -> None:
        # Auto-generate slugs for each language from their corresponding names
        from django.conf import settings
        languages = [lang[0] for lang in settings.LANGUAGES]
        
        for lang in languages:
            name_field = f'name_{lang}'
            slug_field = f'slug_{lang}'
            
            # Get the name for this language
            name_value = getattr(self, name_field, None)
            slug_value = getattr(self, slug_field, None)
            
            # Generate slug if name exists but slug doesn't
            if name_value and not slug_value:
                setattr(self, slug_field, slugify(name_value))
        
        # Set the base slug field from slug_en (English as default)
        # This ensures the base 'slug' field is always populated for lookups
        if hasattr(self, 'slug_en') and self.slug_en:
            self.slug = self.slug_en
        
        super().save(*args, **kwargs)


class ServiceCategory(models.Model):
    """
    Service Category model (e.g., Car Rental, Hotel Booking).
    name field is translatable via django-modeltranslation.
    """
    name = models.CharField(max_length=255, help_text="Category name (translatable)")
    subtitle = models.CharField(max_length=255, help_text="Category subtitle (translatable)", default="", blank=True, null=True)
    slug = models.SlugField(max_length=255, unique=True, help_text="URL-safe identifier")
    description = models.TextField(help_text="Category description (translatable)", default="", blank=True, null=True)
    thumbnail = models.ImageField(
        upload_to='services/thumbnails/',
        help_text="Main category image",
        default="",
        blank=True,
        null=True
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Display this category"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers first)"
    )
    featured = models.BooleanField(
        default=False,
        help_text="Display this category as featured"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Type hints for reverse relations
    if TYPE_CHECKING:
        service_items: RelatedManager['ServiceItem']
    
    class Meta:
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"
        ordering = ['name']
    
    def __str__(self) -> str:
        return self.name
    
    def save(self, *args, **kwargs) -> None:
        # Auto-generate slugs for each language from their corresponding names
        from django.conf import settings
        languages = [lang[0] for lang in settings.LANGUAGES]
        
        for lang in languages:
            name_field = f'name_{lang}'
            slug_field = f'slug_{lang}'
            
            # Get the name for this language
            name_value = getattr(self, name_field, None)
            slug_value = getattr(self, slug_field, None)
            
            # Generate slug if name exists but slug doesn't
            if name_value and not slug_value:
                setattr(self, slug_field, slugify(name_value))
        
        # Set the base slug field from slug_en (English as default)
        # This ensures the base 'slug' field is always populated for lookups
        if hasattr(self, 'slug_en') and self.slug_en:
            self.slug = self.slug_en
        
        super().save(*args, **kwargs)


class ServiceItem(models.Model):
    """
    Service Item model - The actual service/product (e.g., BMW X5 2024).
    title and description fields are translatable via django-modeltranslation.
    """
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.CASCADE,
        related_name='service_items',
        help_text="Service category"
    )
    title = models.CharField(max_length=255, help_text="Service title (translatable)")
    subtitle = models.CharField(max_length=255, help_text="Service subtitle (translatable)", default="", blank=True, null=True)
    slug = models.SlugField(max_length=255, unique=True, help_text="URL-safe identifier")
    description = models.TextField(help_text="Service description (translatable)", default="", blank=True, null=True)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Service price"
    )
    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Discounted price"
    )
    per_person = models.BooleanField(
        default=False,
        help_text="Is the service per person?"
    )
    thumbnail = models.ImageField(
        upload_to='services/thumbnails/',
        help_text="Main service image"
    )
    tags = models.ManyToManyField(
        Tag,
        related_name='service_items',
        blank=True,
        help_text="Tags for this service item"
    )
    google_maps_link = models.URLField(
        blank=True,
        null=True,
        help_text="Google Maps location link (optional)"
    )
    location = models.TextField(
        blank=True,
        null=True,
        help_text="Location description (translatable, optional)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Type hints for reverse relations
    if TYPE_CHECKING:
        likes: RelatedManager['Like']
        comments: RelatedManager['Comment']
        ratings: RelatedManager['Rating']
        gallery_images: RelatedManager['ServiceGallery']
        highlights: RelatedManager['ServiceHighlight']
    
    class Meta:
        verbose_name = "Service Item"
        verbose_name_plural = "Service Items"
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return self.title
    
    def save(self, *args, **kwargs) -> None:
        # Auto-generate slugs for each language from their corresponding titles
        from django.conf import settings
        languages = [lang[0] for lang in settings.LANGUAGES]
        
        for lang in languages:
            title_field = f'title_{lang}'
            slug_field = f'slug_{lang}'
            
            # Get the title for this language
            title_value = getattr(self, title_field, None)
            slug_value = getattr(self, slug_field, None)
            
            # Generate slug if title exists but slug doesn't
            if title_value and not slug_value:
                setattr(self, slug_field, slugify(title_value))
        
        # Set the base slug field from slug_en (English as default)
        # This ensures the base 'slug' field is always populated for lookups
        if hasattr(self, 'slug_en') and self.slug_en:
            self.slug = self.slug_en
        
        super().save(*args, **kwargs)
    
    # Note: likes_count, comments_count, average_rating (avg_rating), and ratings_count
    # are provided via annotations in the ServiceItemViewSet for better performance.
    # They are not defined as properties to avoid conflicts with query annotations.


class ServiceGallery(models.Model):
    """
    Service Gallery model - Allows multiple images per service item.
    """
    service_item = models.ForeignKey(
        ServiceItem,
        on_delete=models.CASCADE,
        related_name='gallery_images',
        help_text="Related service item"
    )
    image = models.ImageField(
        upload_to='services/gallery/',
        help_text="Gallery image"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers first)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Service Gallery Image"
        verbose_name_plural = "Service Gallery Images"
        ordering = ['order', 'created_at']
    
    def __str__(self) -> str:
        return f"Gallery image for {self.service_item.title}"


class ServiceHighlight(models.Model):
    """
    Service Highlight model - Key features/highlights for service items.
    text field is translatable via django-modeltranslation.
    """
    service_item = models.ForeignKey(
        ServiceItem,
        on_delete=models.CASCADE,
        related_name='highlights',
        help_text="Related service item"
    )
    text = models.CharField(
        max_length=255,
        help_text="Highlight text (translatable)"
    )
    icon = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Optional icon name (e.g., 'wifi', 'parking', 'pool')"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers first)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Service Highlight"
        verbose_name_plural = "Service Highlights"
        ordering = ['order', 'created_at']
    
    def __str__(self) -> str:
        return f"{self.text} - {self.service_item.title}"


class Like(models.Model):
    """
    Like model - Users can like service items.
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='service_likes',
        help_text="User who liked the service"
    )
    service_item = models.ForeignKey(
        ServiceItem,
        on_delete=models.CASCADE,
        related_name='likes',
        help_text="Liked service item"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Like"
        verbose_name_plural = "Likes"
        unique_together = ('user', 'service_item')
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return f"{self.user.email} likes {self.service_item.title}"


class Comment(models.Model):
    """
    Comment model - Users can comment on service items.
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='service_comments',
        help_text="User who commented"
    )
    service_item = models.ForeignKey(
        ServiceItem,
        on_delete=models.CASCADE,
        related_name='comments',
        help_text="Service item being commented on"
    )
    text = models.TextField(help_text="Comment text")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Comment"
        verbose_name_plural = "Comments"
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return f"Comment by {self.user.email} on {self.service_item.title}"


class Rating(models.Model):
    """
    Rating model - Users can rate service items from 1 to 5 stars.
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='service_ratings',
        help_text="User who rated the service"
    )
    service_item = models.ForeignKey(
        ServiceItem,
        on_delete=models.CASCADE,
        related_name='ratings',
        help_text="Service item being rated"
    )
    rating = models.PositiveIntegerField(
        help_text="Rating value (1-5 stars)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Rating"
        verbose_name_plural = "Ratings"
        unique_together = ('user', 'service_item')
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return f"{self.user.email} rated {self.service_item.title}: {self.rating} stars"
    
    def clean(self) -> None:
        """Validate that rating is between 1 and 5."""
        from django.core.exceptions import ValidationError
        if self.rating < 1 or self.rating > 5:
            raise ValidationError("Rating must be between 1 and 5 stars.")
    
    def save(self, *args, **kwargs) -> None:
        """Override save to call clean() for validation."""
        self.clean()
        super().save(*args, **kwargs)


class Testimonial(models.Model):
    """
    Testimonial model - Customer reviews and feedback.
    All text fields are translatable via django-modeltranslation.
    """
    name = models.CharField(max_length=100, help_text="Customer name (translatable)")
    title = models.CharField(max_length=200, help_text="Customer title/position (translatable)")
    text = models.TextField(help_text="Testimonial text (translatable)")
    rating = models.PositiveIntegerField(
        default=5,
        help_text="Rating out of 5"
    )
    image = models.ImageField(
        upload_to='testimonials/',
        blank=True,
        null=True,
        help_text="Customer photo"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Display this testimonial on the site"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers first)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"
        ordering = ['order', '-created_at']
    
    def __str__(self) -> str:
        return f"{self.name} - {self.rating} stars"


class Contact(models.Model):
    """
    Contact model - Contact form submissions.
    """
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]
    
    name = models.CharField(max_length=100, help_text="Contact name")
    email = models.EmailField(help_text="Contact email")
    phone = models.CharField(max_length=20, blank=True, help_text="Contact phone")
    subject = models.CharField(max_length=200, help_text="Message subject")
    message = models.TextField(help_text="Message content")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        help_text="Contact status"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"
        ordering = ['-created_at']
    
    def __str__(self) -> str:
        return f"{self.name} - {self.subject}"


class Swiper(models.Model):
    """
    Swiper model - Homepage slider/carousel items.
    All text fields are translatable via django-modeltranslation.
    """
    title = models.CharField(max_length=200, help_text="Slide title (translatable)")
    description = models.TextField(help_text="Slide description (translatable)")
    image = models.ImageField(
        upload_to='swiper/',
        help_text="Slide image",
        blank=True,
        null=True
    )
    link = models.URLField(
        blank=True,
        help_text="Link URL (optional)"
    )
    btn_text = models.CharField(
        max_length=100,
        blank=True,
        help_text="Button text (translatable, optional)"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Display this slide"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers first)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Swiper Slide"
        verbose_name_plural = "Swiper Slides"
        ordering = ['order', '-created_at']
    
    def __str__(self) -> str:
        return self.title



class Brands(models.Model):
    """
    Brands model - Brands displayed on the homepage.
    """
    name = models.CharField(max_length=100, help_text="Brand name",blank=True,null=True)
    image = models.ImageField(
        upload_to='brands/',
        help_text="Brand image"
    )
    link = models.URLField(
        blank=True,
        null=True,
        help_text="Link URL (optional)"
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers first)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Brand"
        verbose_name_plural = "Brands"
        ordering = ['order', '-created_at']
    
    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        # Set order only for new instances (when pk is None)
        if self.pk is None and not self.order and self.order != 0:
            # Get the maximum order value using values() to avoid QuerySet issues
            max_order = Brands.objects.all().aggregate(Max("order"))["order__max"]
            # Set the order to one more than the maximum
            self.order = (max_order or -1) + 1
        
        # Force insert for new instances, update for existing ones
        # This helps avoid issues with django-modeltranslation's QuerySet
        if self.pk is None:
            kwargs['force_insert'] = True
        
        super().save(*args, **kwargs)

        