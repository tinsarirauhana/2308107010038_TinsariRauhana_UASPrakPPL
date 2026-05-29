from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from booking_app.models import Field, Testimonial
from datetime import date, time


class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **kwargs):
        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                password='admin123',
                email='admin@futsalglow.id',
                first_name='Admin',
                last_name='FutsalGlow'
            )
            self.stdout.write(self.style.SUCCESS('Superuser admin dibuat (password: admin123)'))
        else:
            self.stdout.write('Superuser admin sudah ada.')

        # Create fields
        fields_data = [
            {
                'name': 'Lapangan A - Premier',
                'description': 'Lapangan utama dengan rumput sintetis premium Grade A. Pencahayaan LED full-court dan tribun penonton. Cocok untuk turnamen resmi.',
                'price_per_hour': 150000,
                'status': 'available',
                'capacity': 14,
            },
            {
                'name': 'Lapangan B - Standard',
                'description': 'Lapangan standar dengan permukaan vinyl berkualitas. Pencahayaan memadai dan fasilitas lengkap. Pilihan terbaik untuk sesi latihan.',
                'price_per_hour': 100000,
                'status': 'available',
                'capacity': 12,
            },
            {
                'name': 'Lapangan C - Indoor VIP',
                'description': 'Lapangan indoor eksklusif dengan AC dan ruang ganti private. Permukaan parquet kayu untuk kenyamanan maksimal.',
                'price_per_hour': 200000,
                'status': 'available',
                'capacity': 12,
            },
            {
                'name': 'Lapangan D - Mini',
                'description': 'Lapangan mini ideal untuk latihan teknik dan pertandingan 4v4. Ukuran lebih kecil namun tetap memiliki gawang standar.',
                'price_per_hour': 75000,
                'status': 'available',
                'capacity': 8,
            },
        ]

        created_count = 0
        for fd in fields_data:
            if not Field.objects.filter(name=fd['name']).exists():
                Field.objects.create(**fd)
                created_count += 1

        self.stdout.write(self.style.SUCCESS(f'{created_count} lapangan baru dibuat.'))

        # Create testimonials
        testimonials_data = [
            {'customer_name': 'Budi Santoso', 'content': 'Lapangannya bersih dan terawat. Proses booking lewat website sangat mudah, langsung dapat kode konfirmasi. Pasti balik lagi!', 'rating': 5},
            {'customer_name': 'Rani Putri', 'content': 'Saya dan tim kantor rutin booking tiap minggu. Harga terjangkau, fasilitas bagus. Admin juga responsif kalau ada pertanyaan.', 'rating': 5},
            {'customer_name': 'Ahmad Fadlan', 'content': 'Lapangan VIP-nya luar biasa! AC nyaman, lantai kayu premium. Worth the price banget. Recommended buat yang mau main serius.', 'rating': 5},
            {'customer_name': 'Siti Nuraini', 'content': 'Sistem cek booking onlinenya membantu banget. Tinggal masukkan kode, langsung tahu status. Tidak perlu repot telepon.', 'rating': 4},
            {'customer_name': 'Rizal Hakim', 'content': 'Pengalaman pertama booking di sini, dan tidak kecewa. Lapangan sesuai foto, jam buka tepat, dan area parkir luas.', 'rating': 5},
            {'customer_name': 'Dewi Lestari', 'content': 'Untuk harga segitu sudah sangat memuaskan. Cahaya lapangan terang, tidak silau. Cocok untuk main malam hari.', 'rating': 4},
        ]

        testi_count = 0
        for td in testimonials_data:
            if not Testimonial.objects.filter(customer_name=td['customer_name']).exists():
                Testimonial.objects.create(**td)
                testi_count += 1

        self.stdout.write(self.style.SUCCESS(f'{testi_count} testimoni baru dibuat.'))
        self.stdout.write(self.style.SUCCESS('\nSeeding selesai! Login admin: username=admin, password=admin123'))
