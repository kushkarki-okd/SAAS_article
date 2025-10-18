from django.shortcuts import render, redirect,get_object_or_404
from django.db import transaction
from article.models import Client, Domain,GlobalArticle,Feedback
from django_tenants.utils import schema_context, get_public_schema_name
from django.conf import settings
import requests
from workplace.models import  Article

NIP_IO_ROOT = "127.0.0.1.nip.io"

def home_article(request):
    with schema_context(get_public_schema_name()):
        articles = GlobalArticle.objects.all()
    return render(request, "home_article.html", {"articles": articles})


def create_tenant(request):
    """Handle tenant creation"""
    if request.method == "POST":
        print(request.FILES)

        Name = request.POST.get("name")
        subdomain = request.POST.get("subdomain")
        email = request.POST.get("email")
        profile_picture = request.FILES.get("profile_picture") 

        # check if tenant already exists
        if Client.objects.filter(schema_name=subdomain).exists():
            return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

        # create inside a transaction
        with transaction.atomic():
            tenant = Client(schema_name=subdomain, Name=Name, Email=email,
            profile_picture=profile_picture,)
            tenant.save()

            Domain.objects.create(
                domain=f"{subdomain}.{NIP_IO_ROOT}",
                tenant=tenant,
                is_primary=True
            )

        return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

    return render(request, "create_tenant.html")


def enter_tenant(request):
    """Redirect into existing tenant"""
    if request.method == "POST":
        subdomain = request.POST.get("subdomain")
        return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

    return render(request, "enter_tenant.html")

def article_detail(request, pk):
    article = get_object_or_404(GlobalArticle, pk=pk)
    return render(request, "article_details.html", {"article": article})


def news_list(request):
    url = "https://real-time-news-data.p.rapidapi.com/search"
    querystring = {
        "query": "technology",
        "limit": "10",
        "time_published": "anytime",
        "country": "US",
        "lang": "en"
    }

    headers = {
        "x-rapidapi-key": settings.RAPIDAPI_KEY,
        "x-rapidapi-host": "real-time-news-data.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)

    articles = []  # ✅ always initialize
    try:
        data = response.json()
      
        # check which key has the list of articles
        if "data" in data:
            articles = data["data"]
        elif "articles" in data:
            articles = data["articles"]
        elif "results" in data:
            articles = data["results"]

        if articles:
            print("First article:", articles[0])  # ✅ safe debug

    except Exception as e:
        print("API error:", e)

    return render(request, "news_list.html", {"articles": articles})

def feedback(request, pk):
    article = get_object_or_404(GlobalArticle, pk=pk)
    feedbacks = article.feedbacks.all().order_by("-created_at")

    if request.method == "POST":
        name = request.POST.get("name")
        comment = request.POST.get("comment")
        if name and comment:
            Feedback.objects.create(article=article, name=name, comment=comment)
            return redirect("feedback", pk=pk)

    return render(request, "feedback.html", {"article": article, "feedbacks": feedbacks})