from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='PlayerProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('xp', models.IntegerField(default=0)),
                ('rank', models.CharField(choices=[('Novice', 'Novice'), ('Apprentice', 'Apprentice'), ('Adept', 'Adept'), ('Master', 'Master')], default='Novice', max_length=20)),
                ('selected_language', models.CharField(choices=[('python', 'Python'), ('java', 'Java')], default='python', max_length=10)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='Level',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('number', models.PositiveIntegerField(unique=True)),
                ('title', models.CharField(max_length=100)),
                ('story', models.TextField()),
                ('syntax', models.TextField()),
                ('example', models.TextField()),
                ('hint', models.TextField()),
                ('quiz', models.TextField()),
                ('answer', models.TextField()),
                ('language', models.CharField(choices=[('python', 'Python'), ('java', 'Java')], default='python', max_length=10)),
                ('xp_reward', models.PositiveIntegerField(default=10)),
            ],
        ),
    ]