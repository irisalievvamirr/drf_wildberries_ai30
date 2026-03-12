from django.contrib import admin
from .models import (UserProfile, Category, SubCategory, Product, ImageProduct, Review, Cart, CartItem, Favorite)
from modeltranslation.admin import TranslationAdmin

class SubCategoryInline(admin.TabularInline):
    model = SubCategory
    extra = 1

class ImageProductInline(admin.TabularInline):
    model = ImageProduct
    extra = 1


admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Favorite)



@admin.register(Product)
class AllAdmin(TranslationAdmin):
    inlines = [ImageProductInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(Category, SubCategory)
class CategoryAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }