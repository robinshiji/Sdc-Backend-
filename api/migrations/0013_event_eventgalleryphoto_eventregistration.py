# Generated manually to match Event, EventGalleryPhoto, and EventRegistration models

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0012_alter_course_brochure_alter_jobapplication_resume'),
    ]

    operations = [
        migrations.CreateModel(
            name='Event',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255)),
                ('category', models.CharField(choices=[('Seminar', 'Seminar'), ('Webinar', 'Webinar'), ('Workshop', 'Workshop'), ('Bootcamp', 'Bootcamp'), ('Other', 'Other')], default='Seminar', max_length=50)),
                ('date', models.CharField(max_length=100)),
                ('time', models.CharField(blank=True, default='', max_length=100)),
                ('mode', models.CharField(choices=[('Offline', 'Offline'), ('Online', 'Online'), ('Hybrid', 'Hybrid')], default='Offline', max_length=50)),
                ('location', models.CharField(blank=True, default='', max_length=255)),
                ('speaker', models.CharField(blank=True, default='', max_length=255)),
                ('speaker_role', models.CharField(blank=True, default='', max_length=255)),
                ('image', models.ImageField(blank=True, null=True, upload_to='events/')),
                ('description', models.TextField()),
                ('highlights', models.JSONField(blank=True, default=list)),
                ('entry_label', models.CharField(default='Free Entry', max_length=100)),
                ('is_active', models.BooleanField(default=True)),
                ('order', models.PositiveIntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'verbose_name': 'Event',
                'verbose_name_plural': 'Events',
                'ordering': ['order', '-created_at'],
            },
        ),
        migrations.CreateModel(
            name='EventGalleryPhoto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(blank=True, default='', max_length=255)),
                ('category', models.CharField(blank=True, default='Event Photo', max_length=100)),
                ('image', models.ImageField(upload_to='events/gallery/')),
                ('order', models.PositiveIntegerField(default=0)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'verbose_name': 'Event Gallery Photo',
                'verbose_name_plural': 'Event Gallery Photos',
                'ordering': ['order', '-created_at'],
            },
        ),
        migrations.CreateModel(
            name='EventRegistration',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('event_title', models.CharField(blank=True, default='', max_length=255)),
                ('name', models.CharField(max_length=255)),
                ('email', models.EmailField(max_length=254)),
                ('phone', models.CharField(max_length=20)),
                ('college_or_city', models.CharField(blank=True, default='', max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('event', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='registrations', to='api.event')),
            ],
            options={
                'verbose_name': 'Event Registration',
                'verbose_name_plural': 'Event Registrations',
                'ordering': ['-created_at'],
            },
        ),
    ]

