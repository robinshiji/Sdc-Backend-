from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0013_event_eventgalleryphoto_eventregistration'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='event',
            name='highlights',
        ),
    ]

