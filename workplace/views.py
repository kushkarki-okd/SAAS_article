from django.shortcuts import render, redirect, get_object_or_404
from .models import Article
from.forms import *
from django_tenants.utils import get_public_schema_name, schema_context
from  article.models import Client,GlobalArticle
from django.core.files.base import ContentFile
# Create your views here.
def home_work(request):
    saved_articles = Article.objects.all().order_by("-created_at")
    tenant = request.tenant 
    return render(request,'home_work.html',{"saved_articles": saved_articles,"tenant": tenant})
def article_create(request):
    if request.method == "POST":
        print("POST received") 
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save()  # save instance
            print("Article saved:", article.title)
            return redirect("home_work")  # redirect after saving ,pk=article.pk
        else:
            print("Form errors:", form.errors)  # debug why not saving
    else:
        print("GET request")
        form = ArticleForm()

    return render(request, "article_create.html", {"form": form})


def article_update(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect("home_work")
    else:
        form = ArticleForm(instance=article)

    return render(request, "article_create.html", {"form": form, "article": article})

'''def publish_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == "POST":
        summary = request.POST.get("summary")

        # Save summary in tenant schema
        article.summary = summary
        article.status = "published"
        article.save()
        
        # Save copy to shared schema
        with schema_context(get_public_schema_name()):
            global_article = GlobalArticle.objects.create(
                tenant_name=request.tenant.Name,
                tenant_profile_picture=request.tenant.profile_picture,
                title=article.title,
                content=article.content,
                summary=summary,
                cover_photo=article.cover_photo,   # ✅ copy cover photo directly
            )
            if article.cover_photo:
        # Reopen the tenant file and save a copy in public
                 with article.cover_photo.open("rb") as f:
                    global_article.cover_photo.save(article.cover_photo.name, ContentFile(f.read()), save=True)

        return redirect("home_article")  # After posting

    return render(request, "summery_page.html", {"article": article})'''
def publish_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == "POST":
        summary = request.POST.get("summary")

        # Save inside tenant schema
        article.summary = summary
        article.status = "published"
        article.save()

        # Prepare cover file copy BEFORE switching schema
        cover_copy = None
        if article.cover_photo:
            with article.cover_photo.open("rb") as f:
                cover_copy = (article.cover_photo.name, f.read())

        # Switch to public schema
        with schema_context(get_public_schema_name()):
            global_article = GlobalArticle.objects.create(
                tenant_name=request.tenant.Name,
                tenant_profile_picture=request.tenant.profile_picture,
                title=article.title,
                content=article.content,
                summary=summary,
            )
            if cover_copy:
                global_article.cover_photo.save(cover_copy[0], ContentFile(cover_copy[1]), save=True)

        return redirect("home_article")

    return render(request, "summery_page.html", {"article": article})
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == "POST":
        article.delete()
        return redirect("home_work")
    return redirect("home_work")