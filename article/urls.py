from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('',views.home_article,name='home_article'),
    path('create_tenant/',views.create_tenant,name='create'),
    path('enter_tenant/',views.enter_tenant,name='enter'),
    path("article/<int:pk>/", views.article_detail, name="article_detail"),
    path("article/<int:pk>/feedback/", views.feedback, name="feedback"),
    path("news/", views.news_list, name="news_list"),
   # path('pages/',views.pages ,name='pages')
   
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
