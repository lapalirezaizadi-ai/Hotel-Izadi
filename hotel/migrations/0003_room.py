from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('hotel', '0002_product_rename_contactmessage_contact_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='Room',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=150)),
                ('room_type', models.CharField(blank=True, max_length=100)),
                ('price', models.PositiveIntegerField(default=0)),
                ('capacity', models.PositiveIntegerField(default=2)),
                ('image', models.CharField(default='images/room_traditional.jpg', max_length=255)),
                ('description', models.TextField(blank=True)),
                ('features', models.CharField(blank=True, default='تهویه هوشمند، اینترنت پرسرعت، صبحانه رایگان', max_length=255)),
                ('is_available', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'verbose_name': 'اتاق',
                'verbose_name_plural': 'اتاق‌ها',
                'db_table': 'room',
            },
        ),
    ]
