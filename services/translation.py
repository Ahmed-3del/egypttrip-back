from modeltranslation.translator import translator, TranslationOptions
from .models import ServiceCategory, ServiceItem, Testimonial, Swiper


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
    """
    fields = ('title', 'description', 'subtitle', 'slug')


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


# Register translations
translator.register(ServiceCategory, ServiceCategoryTranslationOptions)
translator.register(ServiceItem, ServiceItemTranslationOptions)
translator.register(Testimonial, TestimonialTranslationOptions)
translator.register(Swiper, SwiperTranslationOptions)
