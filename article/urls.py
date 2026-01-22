from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"students", views.StudentsViewSet)


urlpatterns = [
    path("", views.index, name="article_index"),
    path("api/", include(router.urls), name="api"),
]
