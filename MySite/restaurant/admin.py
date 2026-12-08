from django.contrib import admin
from .models import MenuCategory, Dish

class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'order')
    list_display_links = ('id', 'name')
    search_fields = ('name',)
    # Позволяет менять порядок отображения прямо в таблице
    list_editable = ('order',) 

class DishAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'weight')
    list_display_links = ('id', 'name')
    search_fields = ('name', 'description')
    # Позволяет менять цену прямо в таблице
    list_editable = ('price',) 
    list_filter = ('category',)

admin.site.register(MenuCategory, MenuCategoryAdmin)
admin.site.register(Dish, DishAdmin)