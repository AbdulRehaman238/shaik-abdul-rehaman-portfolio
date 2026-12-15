from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Profile', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(default='Your Name', max_length=120)),
            ('role', models.CharField(default='Product Designer & Developer', max_length=160)),
            ('tagline', models.CharField(blank=True, default='I turn complex ideas into simple, thoughtful digital experiences.', max_length=220)),
            ('about', models.TextField(blank=True)), ('email', models.EmailField(blank=True, max_length=254)),
            ('phone', models.CharField(blank=True, max_length=40)), ('location', models.CharField(blank=True, max_length=120)),
            ('profile_picture', models.ImageField(blank=True, null=True, upload_to='profile/')),
            ('resume', models.FileField(blank=True, null=True, upload_to='documents/')),
            ('github_url', models.URLField(blank=True)), ('linkedin_url', models.URLField(blank=True)),
            ('behance_url', models.URLField(blank=True)), ('updated_at', models.DateTimeField(auto_now=True)),
        ]),
        migrations.CreateModel(name='Skill', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=80)), ('category', models.CharField(blank=True, max_length=80)),
            ('proficiency', models.PositiveSmallIntegerField(default=80, help_text='0 to 100')),
            ('sort_order', models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name='Project', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('title', models.CharField(max_length=140)), ('category', models.CharField(blank=True, max_length=100)),
            ('summary', models.TextField()), ('image', models.ImageField(blank=True, null=True, upload_to='projects/')),
            ('project_url', models.URLField(blank=True)), ('year', models.CharField(blank=True, max_length=12)),
            ('featured', models.BooleanField(default=True)), ('sort_order', models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name='Experience', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('role', models.CharField(max_length=140)), ('organization', models.CharField(max_length=140)),
            ('period', models.CharField(max_length=80)), ('description', models.TextField(blank=True)),
            ('sort_order', models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name='Education', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('qualification', models.CharField(max_length=140)), ('institution', models.CharField(max_length=160)),
            ('period', models.CharField(blank=True, max_length=80)), ('details', models.TextField(blank=True)),
            ('sort_order', models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name='Testimonial', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('person', models.CharField(max_length=120)), ('designation', models.CharField(blank=True, max_length=140)),
            ('quote', models.TextField()), ('avatar', models.ImageField(blank=True, null=True, upload_to='testimonials/')),
            ('sort_order', models.PositiveIntegerField(default=0)),
        ]),
        migrations.CreateModel(name='ContactMessage', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('name', models.CharField(max_length=120)), ('email', models.EmailField(max_length=254)),
            ('subject', models.CharField(blank=True, max_length=180)), ('message', models.TextField()),
            ('created_at', models.DateTimeField(auto_now_add=True)), ('is_read', models.BooleanField(default=False)),
        ]),
    ]
