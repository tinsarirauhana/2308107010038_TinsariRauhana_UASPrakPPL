from django.contrib import admin
from .models import Field, Booking, Testimonial, Gallery


@admin.register(Field)
class FieldAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_per_hour', 'status', 'capacity']
    list_filter = ['status']
    search_fields = ['name']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'field', 'booking_date', 'start_time', 'end_time', 'status', 'total_price']
    list_filter = ['status', 'booking_date']
    search_fields = ['customer_name', 'customer_phone', 'customer_email']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'rating', 'is_active', 'created_at']
    list_filter = ['is_active', 'rating']


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'created_at']
    list_filter = ['is_active']
