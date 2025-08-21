from django.contrib import admin
from .models import Category, Cinema, Comment, Profile, FavoriteCinema, Customer, Order, OrderCinema, ShippingAddress, \
    City


# Register your models here.

class DesignAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'views', 'created_at', 'author']
    list_display_links = ['id', 'title']
    list_filter = ['category']
    search_fields = ['title']


class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'cinema', 'created_at']


admin.site.register(Category)
admin.site.register(Cinema, DesignAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Profile)
admin.site.register(FavoriteCinema)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(OrderCinema)
admin.site.register(ShippingAddress)
admin.site.register(City)
