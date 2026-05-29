from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import date, timedelta
from .models import Field, Booking, Testimonial, Gallery
from .forms import (BookingForm, FieldForm, BookingAdminForm,
                    TestimonialForm, GalleryForm, AdminLoginForm)


def is_admin(user):
    return user.is_staff or user.is_superuser


# ========== PUBLIC VIEWS ==========

def landing_page(request):
    fields = Field.objects.filter(status='available')[:6]
    testimonials = Testimonial.objects.filter(is_active=True)[:6]
    gallery = Gallery.objects.filter(is_active=True)[:6]
    total_bookings = Booking.objects.filter(status='completed').count()
    context = {
        'fields': fields,
        'testimonials': testimonials,
        'gallery': gallery,
        'total_bookings': total_bookings,
    }
    return render(request, 'public/landing.html', context)


def field_list(request):
    fields = Field.objects.filter(status='available')
    return render(request, 'public/fields.html', {'fields': fields})


def field_detail(request, pk):
    field = get_object_or_404(Field, pk=pk)
    bookings = Booking.objects.filter(
        field=field,
        booking_date__gte=date.today(),
        status__in=['pending', 'confirmed']
    ).order_by('booking_date', 'start_time')
    return render(request, 'public/field_detail.html', {'field': field, 'bookings': bookings})


def booking_create(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            messages.success(request, f'Booking berhasil! Kode booking Anda: BK-{booking.pk:04d}')
            return redirect('booking_success', pk=booking.pk)
    else:
        field_id = request.GET.get('field')
        initial = {}
        if field_id:
            initial['field'] = field_id
        form = BookingForm(initial=initial)

    fields = Field.objects.filter(status='available')
    return render(request, 'public/booking_form.html', {'form': form, 'fields': fields})


def booking_success(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'public/booking_success.html', {'booking': booking})


def booking_check(request):
    booking = None
    if request.method == 'POST':
        code = request.POST.get('code', '').strip()
        try:
            pk = int(code.replace('BK-', '').replace('bk-', ''))
            booking = Booking.objects.get(pk=pk)
        except (ValueError, Booking.DoesNotExist):
            messages.error(request, 'Kode booking tidak ditemukan.')
    return render(request, 'public/booking_check.html', {'booking': booking})


# ========== ADMIN AUTH ==========

def admin_login(request):
    if request.user.is_authenticated and is_admin(request.user):
        return redirect('admin_dashboard')

    if request.method == 'POST':
        form = AdminLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if is_admin(user):
                login(request, user)
                return redirect('admin_dashboard')
            else:
                messages.error(request, 'Akun ini tidak memiliki akses admin.')
        else:
            messages.error(request, 'Username atau password salah.')
    else:
        form = AdminLoginForm()
    return render(request, 'admin_panel/login.html', {'form': form})


def admin_logout(request):
    logout(request)
    return redirect('landing_page')


# ========== ADMIN DASHBOARD ==========

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    today = date.today()
    total_bookings = Booking.objects.count()
    pending_bookings = Booking.objects.filter(status='pending').count()
    confirmed_bookings = Booking.objects.filter(status='confirmed').count()
    today_bookings = Booking.objects.filter(booking_date=today).count()
    total_revenue = Booking.objects.filter(status='completed').aggregate(
        total=Sum('total_price'))['total'] or 0
    total_fields = Field.objects.count()
    recent_bookings = Booking.objects.select_related('field').order_by('-created_at')[:8]

    weekly_data = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        count = Booking.objects.filter(booking_date=day).count()
        weekly_data.append({'day': day.strftime('%d/%m'), 'count': count})

    context = {
        'total_bookings': total_bookings,
        'pending_bookings': pending_bookings,
        'confirmed_bookings': confirmed_bookings,
        'today_bookings': today_bookings,
        'total_revenue': total_revenue,
        'total_fields': total_fields,
        'recent_bookings': recent_bookings,
        'weekly_data': weekly_data,
    }
    return render(request, 'admin_panel/dashboard.html', context)


# ========== ADMIN FIELD CRUD ==========

@login_required
@user_passes_test(is_admin)
def admin_field_list(request):
    q = request.GET.get('q', '')
    fields = Field.objects.all()
    if q:
        fields = fields.filter(name__icontains=q)
    return render(request, 'admin_panel/field_list.html', {'fields': fields, 'q': q})


@login_required
@user_passes_test(is_admin)
def admin_field_create(request):
    if request.method == 'POST':
        form = FieldForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Lapangan berhasil ditambahkan.')
            return redirect('admin_field_list')
    else:
        form = FieldForm()
    return render(request, 'admin_panel/field_form.html', {'form': form, 'action': 'Tambah'})


@login_required
@user_passes_test(is_admin)
def admin_field_edit(request, pk):
    field = get_object_or_404(Field, pk=pk)
    if request.method == 'POST':
        form = FieldForm(request.POST, request.FILES, instance=field)
        if form.is_valid():
            form.save()
            messages.success(request, 'Lapangan berhasil diperbarui.')
            return redirect('admin_field_list')
    else:
        form = FieldForm(instance=field)
    return render(request, 'admin_panel/field_form.html', {'form': form, 'action': 'Edit', 'field': field})


@login_required
@user_passes_test(is_admin)
def admin_field_delete(request, pk):
    field = get_object_or_404(Field, pk=pk)
    if request.method == 'POST':
        field.delete()
        messages.success(request, 'Lapangan berhasil dihapus.')
        return redirect('admin_field_list')
    return render(request, 'admin_panel/confirm_delete.html', {'object': field, 'type': 'Lapangan'})


# ========== ADMIN BOOKING CRUD ==========

@login_required
@user_passes_test(is_admin)
def admin_booking_list(request):
    q = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    bookings = Booking.objects.select_related('field').all()
    if q:
        bookings = bookings.filter(
            Q(customer_name__icontains=q) |
            Q(customer_phone__icontains=q) |
            Q(customer_email__icontains=q)
        )
    if status_filter:
        bookings = bookings.filter(status=status_filter)
    context = {
        'bookings': bookings,
        'q': q,
        'status_filter': status_filter,
        'status_choices': Booking.STATUS_CHOICES,
    }
    return render(request, 'admin_panel/booking_list.html', context)


@login_required
@user_passes_test(is_admin)
def admin_booking_create(request):
    if request.method == 'POST':
        form = BookingAdminForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Booking berhasil ditambahkan.')
            return redirect('admin_booking_list')
    else:
        form = BookingAdminForm()
    return render(request, 'admin_panel/booking_form.html', {'form': form, 'action': 'Tambah'})


@login_required
@user_passes_test(is_admin)
def admin_booking_edit(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        form = BookingAdminForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, 'Booking berhasil diperbarui.')
            return redirect('admin_booking_list')
    else:
        form = BookingAdminForm(instance=booking)
    return render(request, 'admin_panel/booking_form.html', {'form': form, 'action': 'Edit', 'booking': booking})


@login_required
@user_passes_test(is_admin)
def admin_booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == 'POST':
        booking.delete()
        messages.success(request, 'Booking berhasil dihapus.')
        return redirect('admin_booking_list')
    return render(request, 'admin_panel/confirm_delete.html', {'object': booking, 'type': 'Booking'})


# ========== ADMIN TESTIMONIAL CRUD ==========

@login_required
@user_passes_test(is_admin)
def admin_testimonial_list(request):
    testimonials = Testimonial.objects.all()
    return render(request, 'admin_panel/testimonial_list.html', {'testimonials': testimonials})


@login_required
@user_passes_test(is_admin)
def admin_testimonial_create(request):
    if request.method == 'POST':
        form = TestimonialForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Testimoni berhasil ditambahkan.')
            return redirect('admin_testimonial_list')
    else:
        form = TestimonialForm()
    return render(request, 'admin_panel/testimonial_form.html', {'form': form, 'action': 'Tambah'})


@login_required
@user_passes_test(is_admin)
def admin_testimonial_edit(request, pk):
    testimonial = get_object_or_404(Testimonial, pk=pk)
    if request.method == 'POST':
        form = TestimonialForm(request.POST, instance=testimonial)
        if form.is_valid():
            form.save()
            messages.success(request, 'Testimoni berhasil diperbarui.')
            return redirect('admin_testimonial_list')
    else:
        form = TestimonialForm(instance=testimonial)
    return render(request, 'admin_panel/testimonial_form.html', {'form': form, 'testimonial': testimonial})


@login_required
@user_passes_test(is_admin)
def admin_testimonial_delete(request, pk):
    testimonial = get_object_or_404(Testimonial, pk=pk)
    if request.method == 'POST':
        testimonial.delete()
        messages.success(request, 'Testimoni berhasil dihapus.')
        return redirect('admin_testimonial_list')
    return render(request, 'admin_panel/confirm_delete.html', {'object': testimonial, 'type': 'Testimoni'})


# ========== ADMIN GALLERY CRUD ==========

@login_required
@user_passes_test(is_admin)
def admin_gallery_list(request):
    gallery = Gallery.objects.all()
    return render(request, 'admin_panel/gallery_list.html', {'gallery': gallery})


@login_required
@user_passes_test(is_admin)
def admin_gallery_create(request):
    if request.method == 'POST':
        form = GalleryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Foto galeri berhasil ditambahkan.')
            return redirect('admin_gallery_list')
    else:
        form = GalleryForm()
    return render(request, 'admin_panel/gallery_form.html', {'form': form, 'action': 'Tambah'})


@login_required
@user_passes_test(is_admin)
def admin_gallery_edit(request, pk):
    item = get_object_or_404(Gallery, pk=pk)
    if request.method == 'POST':
        form = GalleryForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, 'Foto galeri berhasil diperbarui.')
            return redirect('admin_gallery_list')
    else:
        form = GalleryForm(instance=item)
    return render(request, 'admin_panel/gallery_form.html', {'form': form, 'action': 'Edit', 'item': item})


@login_required
@user_passes_test(is_admin)
def admin_gallery_delete(request, pk):
    item = get_object_or_404(Gallery, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Foto galeri berhasil dihapus.')
        return redirect('admin_gallery_list')
    return render(request, 'admin_panel/confirm_delete.html', {'object': item, 'type': 'Galeri'})


def testimonial_create(request):
    error = None
    code = ''

    if request.method == 'POST':
        code = request.POST.get('booking_code', '').strip()
        name = request.POST.get('customer_name', '').strip()
        content = request.POST.get('content', '').strip()
        rating = int(request.POST.get('rating', 5))
        email = request.POST.get('email', '').strip().lower()

        try:
            pk = int(code.replace('BK-', '').replace('bk-', ''))
            booking = Booking.objects.get(pk=pk, status='completed')
        except (ValueError, Booking.DoesNotExist):
            error = 'Kode booking tidak ditemukan atau belum berstatus Selesai.'
            return render(request, 'public/testimonial_form.html', {'error': error, 'code': code})

        if booking.customer_email.lower() != email:
            error = 'Email tidak sesuai dengan data booking.'
            return render(request, 'public/testimonial_form.html', {'error': error, 'code': code})

        if booking.has_reviewed:
            error = 'Kode booking ini sudah pernah digunakan untuk menulis ulasan.'
            return render(request, 'public/testimonial_form.html', {'error': error, 'code': code})

        if name and content:
            Testimonial.objects.create(
                customer_name=name,
                content=content,
                rating=rating,
                is_active=False
            )
            booking.has_reviewed = True
            booking.save(update_fields=['has_reviewed'])
            messages.success(request, 'Ulasan kamu berhasil dikirim! Akan ditampilkan setelah direview.')
            return redirect('landing_page')

    if not code:
        code = request.GET.get('code', '')
    return render(request, 'public/testimonial_form.html', {'error': error, 'code': code})