from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('', views.landing_page, name='landing_page'),
    path('lapangan/', views.field_list, name='field_list'),
    path('lapangan/<int:pk>/', views.field_detail, name='field_detail'),
    path('booking/', views.booking_create, name='booking_create'),
    path('booking/sukses/<int:pk>/', views.booking_success, name='booking_success'),
    path('cek-booking/', views.booking_check, name='booking_check'),
    path('ulasan/', views.testimonial_create, name='testimonial_create'),

    # Admin Auth
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),

    # Admin Dashboard
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),

    # Admin Fields
    path('admin-panel/lapangan/', views.admin_field_list, name='admin_field_list'),
    path('admin-panel/lapangan/tambah/', views.admin_field_create, name='admin_field_create'),
    path('admin-panel/lapangan/<int:pk>/edit/', views.admin_field_edit, name='admin_field_edit'),
    path('admin-panel/lapangan/<int:pk>/hapus/', views.admin_field_delete, name='admin_field_delete'),

    # Admin Bookings
    path('admin-panel/booking/', views.admin_booking_list, name='admin_booking_list'),
    path('admin-panel/booking/tambah/', views.admin_booking_create, name='admin_booking_create'),
    path('admin-panel/booking/<int:pk>/edit/', views.admin_booking_edit, name='admin_booking_edit'),
    path('admin-panel/booking/<int:pk>/hapus/', views.admin_booking_delete, name='admin_booking_delete'),

    # Admin Testimonials
    path('admin-panel/testimoni/', views.admin_testimonial_list, name='admin_testimonial_list'),
    path('admin-panel/testimoni/tambah/', views.admin_testimonial_create, name='admin_testimonial_create'),
    path('admin-panel/testimoni/<int:pk>/edit/', views.admin_testimonial_edit, name='admin_testimonial_edit'),
    path('admin-panel/testimoni/<int:pk>/hapus/', views.admin_testimonial_delete, name='admin_testimonial_delete'),

    # Admin Gallery
    path('admin-panel/galeri/', views.admin_gallery_list, name='admin_gallery_list'),
    path('admin-panel/galeri/tambah/', views.admin_gallery_create, name='admin_gallery_create'),
    path('admin-panel/galeri/<int:pk>/edit/', views.admin_gallery_edit, name='admin_gallery_edit'),
    path('admin-panel/galeri/<int:pk>/hapus/', views.admin_gallery_delete, name='admin_gallery_delete'),
]
