from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=120, default="Your Name")
    role = models.CharField(max_length=160, default="Product Designer & Developer")
    tagline = models.CharField(max_length=220, blank=True, default="I turn complex ideas into simple, thoughtful digital experiences.")
    about = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="documents/", blank=True, null=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    behance_url = models.URLField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Portfolio profile"
        verbose_name_plural = "Portfolio profile"

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, blank=True)
    proficiency = models.PositiveSmallIntegerField(default=80, help_text="0 to 100")
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["sort_order", "name"]
    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=140)
    category = models.CharField(max_length=100, blank=True)
    summary = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    project_url = models.URLField(blank=True)
    year = models.CharField(max_length=12, blank=True)
    featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["sort_order", "-id"]
    def __str__(self):
        return self.title

class Experience(models.Model):
    role = models.CharField(max_length=140)
    organization = models.CharField(max_length=140)
    period = models.CharField(max_length=80)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["sort_order", "-id"]
    def __str__(self):
        return f"{self.role} — {self.organization}"

class Education(models.Model):
    qualification = models.CharField(max_length=140)
    institution = models.CharField(max_length=160)
    period = models.CharField(max_length=80, blank=True)
    details = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["sort_order", "-id"]
    def __str__(self):
        return f"{self.qualification} — {self.institution}"

class Testimonial(models.Model):
    person = models.CharField(max_length=120)
    designation = models.CharField(max_length=140, blank=True)
    quote = models.TextField()
    avatar = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)
    class Meta:
        ordering = ["sort_order", "-id"]
    def __str__(self):
        return self.person

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    class Meta:
        ordering = ["-created_at"]
    def __str__(self):
        return f"{self.name} — {self.created_at:%Y-%m-%d}"
