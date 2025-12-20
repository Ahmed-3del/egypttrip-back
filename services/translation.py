from modeltranslation.translator import translator, TranslationOptions
from .models import ServiceCategory, ServiceItem, Testimonial, Swiper, Brands, Tag, ServiceHighlight


class TagTranslationOptions(TranslationOptions):
    """
    Translation options for Tag model.
    This will create database columns: name_en, name_de, name_it, name_ar, name_cs, name_nl, name_pl, slug_en, slug_de, etc.
    """
    fields = ('name', 'slug')


class ServiceCategoryTranslationOptions(TranslationOptions):
    """
    Translation options for ServiceCategory model.
    This will create database columns: name_en, name_de, name_it, name_ar, name_cs, name_nl, name_pl
    """
    fields = ('name', 'subtitle', 'description', 'slug')


class ServiceItemTranslationOptions(TranslationOptions):
    """
    Translation options for ServiceItem model.
    This will create database columns for each language:
    - title_en, title_de, title_it, title_ar, title_cs, title_nl, title_pl
    - description_en, description_de, description_it, description_ar, description_cs, description_nl, description_pl
    - location_en, location_de, location_it, location_ar, location_cs, location_nl, location_pl
    """
    fields = ('title', 'description', 'subtitle', 'slug', 'location')


class TestimonialTranslationOptions(TranslationOptions):
    """
    Translation options for Testimonial model.
    This will create database columns for each language:
    - name_en, name_de, name_it, name_ar, name_cs, name_nl, name_pl
    - title_en, title_de, title_it, title_ar, title_cs, title_nl, title_pl
    - text_en, text_de, text_it, text_ar, text_cs, text_nl, text_pl
    """
    fields = ('name', 'title', 'text')


class SwiperTranslationOptions(TranslationOptions):
    """
    Translation options for Swiper model.
    This will create database columns for each language:
    - title_en, title_de, title_it, title_ar, title_cs, title_nl, title_pl
    - description_en, description_de, description_it, description_ar, description_cs, description_nl, description_pl
    - btn_text_en, btn_text_de, btn_text_it, btn_text_ar, btn_text_cs, btn_text_nl, btn_text_pl
    """
    fields = ('title', 'description', 'btn_text')


class BrandsTranslationOptions(TranslationOptions):
    """
    Translation options for Brands model.
    This will create database columns for each language:
    - name_en, name_de, name_it, name_ar, name_cs, name_nl, name_pl
    """
    fields = ('name',)


class ServiceHighlightTranslationOptions(TranslationOptions):
    """
    Translation options for ServiceHighlight model.
    This will create database columns for each language:
    - text_en, text_de, text_it, text_ar, text_cs, text_nl, text_pl
    """
    fields = ('text',)


# Register translations
translator.register(Tag, TagTranslationOptions)
translator.register(ServiceCategory, ServiceCategoryTranslationOptions)
translator.register(ServiceItem, ServiceItemTranslationOptions)
translator.register(Testimonial, TestimonialTranslationOptions)
translator.register(Swiper, SwiperTranslationOptions)
translator.register(Brands, BrandsTranslationOptions)
translator.register(ServiceHighlight, ServiceHighlightTranslationOptions)
