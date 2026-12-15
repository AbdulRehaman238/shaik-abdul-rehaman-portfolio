from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from django.utils.html import strip_tags
from django.http import HttpResponse
from .models import Profile, Skill, Project, Experience, Education, Testimonial, ContactMessage

def home(request):
    profile = Profile.objects.first()
    context = {
        "profile": profile,
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(featured=True),
        "experience": Experience.objects.all(),
        "education": Education.objects.all(),
        "testimonials": Testimonial.objects.all(),
    }
    return render(request, "core/home.html", context)

@require_POST
def contact_submit(request):
    name = strip_tags(request.POST.get("name", "")).strip()
    email = request.POST.get("email", "").strip()
    subject = strip_tags(request.POST.get("subject", "")).strip()
    message = strip_tags(request.POST.get("message", "")).strip()
    if name and email and message:
        ContactMessage.objects.create(name=name[:120], email=email[:254], subject=subject[:180], message=message)
        messages.success(request, "Thanks! Your message has been received.")
    else:
        messages.error(request, "Please complete your name, email and message.")
    return redirect("home")

def robots_txt(request):
    return HttpResponse("User-agent: *\\nAllow: /\\n", content_type="text/plain")
