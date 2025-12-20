from django_filters import rest_framework as filters
from .models import ServiceItem, Tag


class ServiceItemFilter(filters.FilterSet):
    """
    Custom filter for ServiceItem.
    Supports filtering by:
    - tags (comma-separated slugs)
    - min_price and max_price
    - category (slug)
    """
    # Price range filters
    min_price = filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = filters.NumberFilter(field_name='price', lookup_expr='lte')
    
    # Tag filter - supports multiple tags (comma-separated)
    tags = filters.CharFilter(method='filter_tags')
    
    class Meta:
        model = ServiceItem
        fields = ['category__slug', 'min_price', 'max_price', 'tags']
    
    def filter_tags(self, queryset, name, value):
        """
        Filter by multiple tags using comma-separated tag slugs.
        Example: ?tags=beach,luxury will return items that have either beach OR luxury tag.
        """
        if not value:
            return queryset
        
        # Split comma-separated values
        tag_slugs = [slug.strip() for slug in value.split(',') if slug.strip()]
        
        if not tag_slugs:
            return queryset
        
        # Filter for items that have any of the specified tags
        return queryset.filter(tags__slug__in=tag_slugs).distinct()
