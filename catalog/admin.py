from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseCategoryAdmin
from .models import Category, Product


class CategoryInLine(admin.TabularInline):
    model = Category
    extra = 0
    fields = ('name')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name','slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['category', 'title','description','price','sku','is_active']



