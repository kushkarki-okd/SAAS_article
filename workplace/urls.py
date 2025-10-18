from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.home_work,name='home_work'),
    path('create/', views.article_create, name="article_create"),  
    path('article/<int:pk>/', views.article_update, name="article_update"),
    path("article/<int:pk>/publish/", views.publish_article, name="publish_article"),
    path("article/<int:pk>/delete/", views.article_delete, name="article_delete"),


]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



#<int:pk>/