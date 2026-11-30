from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('hotel', '0003_room'),
    ]

    operations = [
        migrations.DeleteModel(
            name='Room',
        ),
        migrations.AlterModelOptions(
            name='product',
            options={'verbose_name': 'اتاق / محصول', 'verbose_name_plural': 'اتاق\u200cها و محصولات'},
        ),
        migrations.AddField(
            model_name='product',
            name='capacity',
            field=models.PositiveIntegerField(default=2),
        ),
        migrations.AddField(
            model_name='product',
            name='features',
            field=models.CharField(blank=True, default='تهویه هوشمند، اینترنت پرسرعت، صبحانه رایگان', max_length=255),
        ),
        migrations.AddField(
            model_name='product',
            name='image',
            field=models.CharField(default='images/room_traditional.jpg', max_length=255),
        ),
        migrations.AddField(
            model_name='product',
            name='room_type',
            field=models.CharField(blank=True, default='اتاق سنتی', max_length=100),
        ),
    ]
