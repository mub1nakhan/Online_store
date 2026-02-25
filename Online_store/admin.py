from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category,Product,AgeGroup
# Register your models here.



class CategoryInline(admin.TabularInline):
    model = Category
    extra = 2
    min_num = 2


    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["id","name","description","price","gender"]
    list_display_links = ["name"]
    search_fields = ["name","gender"]
    