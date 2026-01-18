from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, SocialLinkViewSet

# د اډرسونو تنظیمول
router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'socials', SocialLinkViewSet)

urlpatterns = [
    path('', include(router.urls)),
]